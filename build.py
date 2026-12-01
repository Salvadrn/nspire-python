#!/usr/bin/env python3
"""build.py - genera los 4 archivos para la calculadora en calculadora/.

Uso:  python3 build.py

    calculadora/ap.py       Calculo AP (calcpy + formulas + menu ap)
    calculadora/ai.py       IA: regresion lineal (ai)
    calculadora/fisica.py   Fisica (FISICA)
    calculadora/general.py  los 3 juntos con un menu principal

Cada uno es autocontenido: se instala solo, sin PyLib ni otros archivos.
Si Luna esta compilado en .tools/Luna, genera tambien el .tns de cada uno.
Las piezas viven en src/; NO edites calculadora/ a mano.

Cada pieza marca lo que no entra cuando se junta con otras:
    # --- bundle: skip ---  ...  # --- bundle: end skip ---   (imports)
    # --- autorun ---        (de aqui al final: el arranque de la pieza)
"""
import ast
import re
import builtins
import math
import os
import shutil
import subprocess
import tempfile
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(AQUI, "src")
SALIDA = os.path.join(AQUI, "calculadora")
SKIP_INI = "# --- bundle: skip ---"
SKIP_FIN = "# --- bundle: end skip ---"
AUTORUN = "# --- autorun ---"
LUNA = os.path.join(AQUI, ".tools", "Luna", "luna")

# nombre -> (piezas, funcion que arranca, descripcion)
OBJETIVOS = [
    ("ap", ["calcpy", "formulas", "ap"], "ap", "Calculo AP"),
    ("ai", ["ai"], "ia", "IA: regresion lineal"),
    ("fisica", ["fisica"], "fisica", "Fisica"),
    ("sat", ["sat"], "sat", "SAT Math (estudio)"),
    ("general", ["calcpy", "formulas", "ap", "ai", "fisica", "sat"], "general",
     "Calculo AP + IA + Fisica + SAT"),
]

# FISICA partida. La v10 entera pesa ~168 KB y la calc se REINICIA al
# correrla (2026-11-30); la v9.1, de 86 KB, si corria. Cada parte lleva solo
# las funciones que alcanzan sus menus (mas las de uso comun), y queda mas
# chica que la v9.1. Los numeros del menu principal NO cambian: lo que va
# en otra parte sale como "(en fis2)".
PARTES = [
    ("fis1", ["caida", "vertical", "proyectil", "horizontal", "inclinado",
              "poleas", "equilibrio"],
     "Fisica 1: caida, proyectil, fuerzas, rampa, equilibrio"),
    ("fis2", ["energia", "trabajo"], "Fisica 2: energia y trabajo"),
    ("fis3", ["conversiones", "vectores", "graficas", "mru", "mrua", "derrape"],
     "Fisica 3: unidades, vectores, graficas, MRU, MRUA"),
]
MAX_PARTE = 86000      # bytes: lo que pesaba la v9.1, que si corria

CABEZA = '''\
# {nombre} - {desc}
# Para la TI-Nspire CX II CAS de Adrian (MicroPython 1.11).
# GENERADO por build.py desde src/{piezas}:
# no lo edites a mano; edita src/ y corre  python3 build.py

from math import *
import sys
'''

MENU_GENERAL = '''

# ===================== menu principal =====================

def general():
    try:
        while True:
            print("")
            print("== GENERAL: elige materia ==")
            print("1 Calculo AP")
            print("2 IA: regresion lineal")
            print("3 Fisica")
            print("4 SAT Math (estudio)")
            print("0 salir")
            op = input("? ").strip()
            if op == "0":
                break
            try:
                if op == "1":
                    ap()
                elif op == "2":
                    ia()
                elif op == "3":
                    fisica()
                elif op == "4":
                    sat()
                elif op != "":
                    print("escribe 1, 2, 3, 4 o 0")
            except KeyboardInterrupt:
                print("(interrumpido: de vuelta al menu general)")
            except Exception as err:
                print("Algo fallo: " + str(err))
    except KeyboardInterrupt:
        pass
    print("Para abrir otra vez: general()")
'''

ARRANQUE = '''

# correr el programa otra vez vuelve a abrir el menu
try:
    {fn}()
finally:
    sys.modules.pop(__name__, None)
'''


def procesa(nombre):
    ruta = os.path.join(SRC, nombre + ".py")
    out = []
    saltando = False
    for ln in open(ruta, encoding="utf-8").read().split("\n"):
        s = ln.strip()
        if s == AUTORUN:
            break
        if s == SKIP_INI:
            saltando = True
            continue
        if s == SKIP_FIN:
            saltando = False
            continue
        if saltando or ln.startswith("from math import"):
            continue
        out.append(ln)
    if saltando:
        sys.exit("src/{}.py: falta '{}'".format(nombre, SKIP_FIN))
    return "\n".join(out).strip("\n") + "\n"


def nombres_top(src):
    """Nombres que la pieza define a nivel global (sin contar imports)."""
    ns = set()

    def visita(nodos):
        for n in nodos:
            if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
                ns.add(n.name)
            elif isinstance(n, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
                blancos = n.targets if isinstance(n, ast.Assign) else [n.target]
                for t in blancos:
                    for x in ast.walk(t):
                        if isinstance(x, ast.Name):
                            ns.add(x.id)
            elif isinstance(n, ast.Try):
                visita(n.body)
                for h in n.handlers:
                    visita(h.body)
                visita(n.orelse)
                visita(n.finalbody)
            elif isinstance(n, (ast.If, ast.For, ast.While, ast.With)):
                visita(n.body)
                visita(getattr(n, "orelse", []))

    visita(ast.parse(src).body)
    return ns


# en la Nspire, si la pregunta de input() no cabe en el renglon, la calc
# regresa tambien el pedazo de la pregunta ("paralela): 90" -> numero no
# valido). Las preguntas largas pasan por estas funciones, que las ponen
# en su propio renglon; cualquier otro input() lleva texto corto y fijo.
LARGO_INPUT = 12
ENTRADAS = ("pide", "_ap_entrada", "_ai_entrada", "_sat_entrada")


def revisa_input(nombre, src):
    """Toda pregunta de mas de LARGO_INPUT caracteres va en su renglon y se
    contesta despues de '> ' (asi no depende del ancho ni del tamano de
    letra de la calc). Solo se libra un input() cuyo valor NO se usa
    (pausas tipo '(enter para volver al menu)')."""
    errores = []

    def visita(nodo, fn):
        for h in ast.iter_child_nodes(nodo):
            f2 = h.name if isinstance(h, (ast.FunctionDef, ast.AsyncFunctionDef)) else fn
            pausa = isinstance(nodo, ast.Expr)      # el valor se tira
            if isinstance(h, ast.Call) and isinstance(h.func, ast.Name) \
                    and h.func.id == "input" and fn not in ENTRADAS:
                arg = h.args[0] if h.args else None
                if arg is not None and not (isinstance(arg, ast.Constant)
                                            and isinstance(arg.value, str)):
                    errores.append("{}: input() con pregunta armada en linea {}"
                                   " (usa {})".format(nombre, h.lineno, "/".join(ENTRADAS)))
                elif arg is not None and len(arg.value) > LARGO_INPUT and not pausa:
                    errores.append("{}: input() con pregunta de {} caracteres en"
                                   " linea {} (max {}; usa {})".format(
                                       nombre, len(arg.value), h.lineno,
                                       LARGO_INPUT, "/".join(ENTRADAS)))
            visita(h, f2)

    visita(ast.parse(src), None)
    return errores


def revisa_micropython(nombre, src):
    """Lo que truena en MicroPython 1.11 y CPython no avisa."""
    errores = []
    for n in ast.walk(ast.parse(src)):
        if isinstance(n, ast.JoinedStr):
            errores.append("{}: f-string en linea {}".format(nombre, n.lineno))
        if isinstance(n, ast.NamedExpr):
            errores.append("{}: := en linea {}".format(nombre, n.lineno))
    errores += revisa_input(nombre, src)
    for i, ln in enumerate(src.split("\n")):
        if not ln.isascii() and not ln.lstrip().startswith("#"):
            errores.append("{}: no ASCII fuera de comentario, linea {}"
                           .format(nombre, i + 1))
    return errores


def junta(nombre, piezas, fn, desc):
    partes = [CABEZA.format(nombre=nombre, desc=desc,
                            piezas=", ".join(p + ".py" for p in piezas))]
    duenos = {}
    errores = []
    prohibidos = (set(dir(math)) | set(dir(builtins))) - {"__doc__", "__name__"}
    for p in piezas:
        src = procesa(p)
        errores += revisa_micropython(p, src)
        for n in sorted(nombres_top(src)):
            if n in duenos:
                errores.append("choque: '{}' en {} y en {}".format(
                    n, duenos[n], p))
            elif n in prohibidos:
                errores.append("{}: '{}' tapa un nombre de math/builtins"
                               .format(p, n))
            duenos[n] = p
        partes.append("\n\n# ===================== {} =====================\n\n"
                      .format(p))
        partes.append(src)
    if nombre == "general":
        if "general" in duenos:
            errores.append("choque: 'general' ya existe en " + duenos["general"])
        partes.append(MENU_GENERAL)
    partes.append(ARRANQUE.format(fn=fn))
    if errores:
        sys.exit("NO se genero {}.py:\n  ".format(nombre) + "\n  ".join(errores))
    todo = "".join(partes)
    compile(todo, nombre + ".py", "exec")
    return todo


def recorta(src, menus):
    """Deja en src (fisica ya procesada) solo los menus pedidos y lo que
    alcanzan; el resto de ops queda como ("(en fisN)", None)."""
    i = src.rindex("ops = [")
    j = src.index("]", i) + 1
    ents = re.findall(r'\("([^"]+)", (\w+)\)', src[i:j])
    donde = {}
    for nombre, ms, _ in PARTES:
        for m in ms:
            donde[m] = nombre
    filas = []
    for nom, fn in ents:
        if fn in menus or fn not in donde:
            filas.append('("{}", {})'.format(nom, fn))
        else:
            filas.append('("(en {})", None)'.format(donde[fn]))
    src = src[:i] + "ops = [" + ",\n       ".join(filas) + "]" + src[j:]
    arbol = ast.parse(src)
    ls = src.split("\n")
    nodos = []
    for n in arbol.body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            nombre, tipo = n.name, "def"
        elif isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name):
            nombre, tipo = n.targets[0].id, "def"
        elif isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Subscript):
            nombre, tipo = n.targets[0].value.id, "sub"       # UN_T["ton"] = ...
        else:
            nombre, tipo = None, "otro"
        usa = set(x.id for x in ast.walk(n) if isinstance(x, ast.Name))
        nodos.append((nombre, tipo, n.lineno - 1, n.end_lineno, usa))
    vivos = set()
    pila = ["fisica"]
    while pila:
        x = pila.pop()
        if x in vivos:
            continue
        vivos.add(x)
        for nombre, tipo, _, _, usa in nodos:
            if nombre == x:
                pila.extend(usa)
    out = []
    pos = 0
    for nombre, tipo, ini, fin, _ in nodos:
        out.extend(ls[pos:ini])
        pos = fin
        if tipo != "otro" and nombre not in vivos:
            while out and out[-1].lstrip().startswith("#") \
                    and not out[-1].startswith("# ---"):
                out.pop()                 # el comentario pegado arriba
            continue
        out.extend(ls[ini:fin])
    out.extend(ls[pos:])
    return re.sub(r"\n{4,}", "\n\n\n", "\n".join(out))


def nombres_sueltos(todo, nombre):
    """Nombres globales que el programa usa y nadie define: al recortar
    FISICA, una funcion que falte seria un NameError en pleno examen."""
    arbol = ast.parse(todo)
    defs = set(dir(builtins)) | set(dir(math))
    for n in ast.walk(arbol):
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            defs.add(n.name)
        elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
            defs.add(n.id)
        elif isinstance(n, ast.arg):
            defs.add(n.arg)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            for a in n.names:
                defs.add((a.asname or a.name).split(".")[0])
        elif isinstance(n, ast.ExceptHandler) and n.name:
            defs.add(n.name)
    return sorted(set(n.id for n in ast.walk(arbol)
                      if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)
                      and n.id not in defs))


def junta_parte(nombre, menus, desc):
    src = recorta(procesa("fisica"), menus)
    errores = revisa_micropython(nombre, src)
    todo = CABEZA.format(nombre=nombre, desc=desc, piezas="fisica.py") + \
        "\n\n" + src + ARRANQUE.format(fn="fisica")
    faltan = nombres_sueltos(todo, nombre)
    if faltan:
        errores.append("{}: usa nombres que no quedaron en esta parte: {}".format(
            nombre, ", ".join(faltan)))
    if len(todo) > MAX_PARTE:
        errores.append("{}: {} bytes, mas que la v9.1 ({}): la calc se puede"
                       " reiniciar; pasa un menu a otra parte".format(
                           nombre, len(todo), MAX_PARTE))
    if errores:
        sys.exit("NO se genero {}.py:\n  ".format(nombre) + "\n  ".join(errores))
    compile(todo, nombre + ".py", "exec")
    return todo


def a_tns(py, todo):
    # Luna trabaja en /tmp (fuente y .tns) y el .tns se copia al final: en
    # el Escritorio (iCloud, disco casi lleno) leer el .py recien escrito o
    # escribir el .tns ahi fallaba a ratos ("luna fallo con ap.py")
    tns = py[:-3] + ".tns"
    tmpdir = os.path.join(tempfile.gettempdir(), "nspire_build")
    os.makedirs(tmpdir, exist_ok=True)
    src = os.path.join(tmpdir, os.path.basename(py))
    out = src[:-3] + ".tns"
    with open(src, "w", encoding="utf-8") as f:
        f.write(todo)
    for _ in range(3):
        if os.path.exists(out):
            os.remove(out)      # luna deja un .tns truncado si falla
        r = subprocess.run([LUNA, src, out], stdout=subprocess.DEVNULL)
        if r.returncode == 0 and os.path.exists(out):
            break
    else:
        sys.exit("luna fallo con " + os.path.basename(py))
    with open(out, "rb") as f:
        if f.read(10) != b"*TIMLP0500":
            sys.exit(os.path.basename(tns) + " no trae la cabecera de la Nspire")
    shutil.copyfile(out, tns)
    return os.path.getsize(tns)


def main():
    os.makedirs(SALIDA, exist_ok=True)
    hay_luna = os.path.exists(LUNA)
    trabajos = [(n, junta(n, p, f, d)) for n, p, f, d in OBJETIVOS]
    trabajos += [(n, junta_parte(n, m, d)) for n, m, d in PARTES]
    for nombre, todo in trabajos:
        py = os.path.join(SALIDA, nombre + ".py")
        with open(py, "w", encoding="utf-8") as f:
            f.write(todo)
        linea = "calculadora/{}.py: {} lineas, {:.0f} KB".format(
            nombre, todo.count("\n"), len(todo) / 1024)
        if hay_luna:
            linea += " | .tns {:.0f} KB".format(a_tns(py, todo) / 1024)
        print(linea)
    if not hay_luna:
        print("sin Luna en .tools/: solo .py (pegalos en una pagina Python"
              " del Student Software)")


if __name__ == "__main__":
    main()
