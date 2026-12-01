#!/bin/sh
# Regenera calculadora/ (los 4 archivos) y corre las pruebas en CPython
# y en MicroPython 1.11 con heap limitado (como la calculadora).
# Uso: sh tests/correr.sh        (desde cualquier carpeta)
cd "$(dirname "$0")/.." || exit 1
MP=.tools/micropython/ports/unix/micropython
MALOS=0

python3 build.py || exit 1

corre() {
    # corre <interprete...> -- <archivo> <entradas> <esperado>...
    arch=$1; ent=$2; shift 2
    for interp in py mp; do
        if [ $interp = py ]; then
            out=$(printf "$ent" | python3 "$arch" 2>&1)
        else
            [ -x "$MP" ] || continue
            # OJO: este MicroPython es de 64 bits (cada objeto ocupa mas que
            # en la calc, de 32 bits): son limites de regresion, no la
            # medida real de la Nspire (~2 MB de heap)
            heap=1M
            [ "$arch" = calculadora/general.py ] && heap=1900K
            out=$(printf "$ent" | "$MP" -X heapsize=$heap "$arch" 2>&1)
        fi
        for e in "$@"; do
            case "$out" in
                *"$e"*) ;;
                *) echo "FALLA $arch ($interp): falta '$e'"; MALOS=$((MALOS+1)) ;;
            esac
        done
    done
}

echo "--- bateria (general + sat) ---"
printf '0\n0\n' | python3 tests/pruebas.py | tail -n 12
echo "--- bateria con el error de input() de la Nspire, a varios anchos ---"
for ancho in 14 24 36; do
    printf '0\n0\n' | python3 tests/pruebas.py $ancho | tail -n 2
done
if [ -x "$MP" ]; then
    # la bateria carga general + sat + todos los casos a la vez: necesita
    # mas heap que un archivo solo. Los 4 archivos sueltos (abajo) van a
    # 1M (general, con SAT, a 1500K: necesita ~1.4 MB; la Nspire tiene ~2 MB).
    echo "--- bateria en MicroPython 1.11, heap 2700K (la bateria carga general + sat + casos) ---"
    printf '0\n0\n' | "$MP" -X heapsize=2700K tests/pruebas.py | tail -n 12
else
    echo "(sin MicroPython 1.11 en .tools/: solo se probo en CPython)"
fi

echo "--- los 4 archivos sueltos, como se instalan ---"
corre calculadora/ap.py '2\n-x^2+4*x\n0\n5\n\n0\n' "mas alto: y=4 en x=2"
corre calculadora/ai.py '0\n' "IA: REGRESION LINEAL"
corre calculadora/fisica.py '8\n7\n\n\n\n\n\n\n\n\n4\n1.5\n\n\n\n\n0\n\n0\n' \
    ">>> FISICA v" "t total = 1.616 s" "Saliste de FISICA"
corre calculadora/general.py \
    '1\n2\n-x^2+4*x\n0\n5\n\n0\n2\n0\n3\n8\n7\n\n\n\n\n\n\n\n\n2\n0.4\n\n\n\n\n\n0\n\n0\n0\n' \
    "elige materia" "mas alto: y=4 en x=2" "IA: REGRESION LINEAL" \
    "going up:   v = +2.801 m/s" "Para abrir otra vez: general()"
corre calculadora/sat.py '6\n2\n2\n1\n1\n9\n\n0\n' "SAT MATH" "k = +-6"
# FISICA partida en 3 (la v10 entera reinicia la calc): cada parte debe
# arrancar con MENOS heap que la v9.1 (que si corria y pedia ~450K aqui)
heap_parte() {
    for interp in mp; do
        [ -x "$MP" ] || continue
        out=$(printf "$2" | "$MP" -X heapsize=430K "$1" 2>&1)
        shift 2
        for e in "$@"; do
            case "$out" in
                *"$e"*) ;;
                *) echo "FALLA parte (mp, 430K): falta '$e'"; MALOS=$((MALOS+1)) ;;
            esac
        done
    done
}
corre calculadora/fis1.py '10\n1\n1\n1\n20\n1\n30\n100\n0.2\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n0\n' \
    ">>> FISICA v" "a = 2.868 m/s2" "(en fis2)"
corre calculadora/fis2.py '13\n6\n2\n5\n45\n0.2\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n0\n' \
    ">>> FISICA v" "d = 20.0 m" "(en fis1)"
corre calculadora/fis3.py '1\n1\n250\nKg\ng\n\n\n\n\n\n\n\n\n0\n' ">>> FISICA v" "250,000 g" "(en fis1)"
heap_parte calculadora/fis1.py '0\n' "Saliste de FISICA"
heap_parte calculadora/fis2.py '0\n' "Saliste de FISICA"
heap_parte calculadora/fis3.py '0\n' "Saliste de FISICA"
if [ $MALOS = 0 ]; then echo "5 archivos sueltos + 3 partes de fisica: TODO OK"; fi
