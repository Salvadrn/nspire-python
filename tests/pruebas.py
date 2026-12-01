# pruebas.py - bateria de calculadora/general.py (y de src/sat.py)
# Corre IGUAL en CPython y en MicroPython 1.11 (sin f-strings).
# Desde la raiz del repo (ver tests/correr.sh):
#   printf '0\n0\n' | python3 tests/pruebas.py
#   printf '0\n0\n' | .tools/micropython/ports/unix/micropython \
#                  -X heapsize=1M tests/pruebas.py
# Los '0' de stdin cierran los menus que general y sat abren al importarse.

import sys
sys.path.insert(0, "src")
import sat as S


class _Mod:
    pass


def _carga(ruta, nombre):
    """Carga con exec y no con import: general.py se saca solo de
    sys.modules al cerrar su menu (para volver a correrlo en la calc) y
    el import de CPython truena con KeyError si pasa eso."""
    ns = {"__name__": nombre}
    exec(open(ruta).read(), ns)
    m = _Mod()
    for k in ns:
        setattr(m, k, ns[k])
    return m, ns


E, E_NS = _carga("calculadora/general.py", "general")

_buf = []
_cola = []
_llamadas = [0]

# pruebas.py ANCHO: imita el error de la Nspire (foto del 26-oct): si el
# renglon (lo ya impreso sin salto + la pregunta) llena ANCHO caracteres,
# input() regresa tambien el pedazo de la pregunta del ultimo renglon.
# Toda la bateria debe pasar igual con cualquier ancho (correr.sh prueba
# varios): asi el programa no depende del ancho ni del tamano de letra.
_ANCHO = int(sys.argv[1]) if len(sys.argv) > 1 else 0
_col = [""]
_ecos = [0, 0]       # veces que se disparo; con respuesta tecleada


def _eco(p, r):
    linea = _col[0] + p
    _col[0] = ""
    if _ANCHO and len(linea) >= _ANCHO:
        _ecos[0] += 1
        if r != "":
            _ecos[1] += 1
        return linea[((len(linea) - 1) // _ANCHO) * _ANCHO:] + r
    return r


def _input(p=""):
    _llamadas[0] += 1
    if _llamadas[0] > 600:
        raise KeyboardInterrupt("demasiados input(): ciclo infinito?")
    if p[:2] == "--" or p[:1] == "[":
        return _eco(p, "")             # pausas de pantalla
    if not _cola:
        raise KeyboardInterrupt("faltan entradas en: " + p)
    return _eco(p, _cola.pop(0))


def _print(*a, **k):
    t = " ".join([str(x) for x in a])
    _buf.append(t)
    _col[0] = (_col[0] + t + k.get("end", "\n")).split("\n")[-1]


E_NS["input"] = _input
E_NS["print"] = _print
S.input = _input
S.print = _print

fallas = []
total = [0]


def caso(nombre, fn, entradas, esperados):
    total[0] += 1
    del _buf[:]
    del _cola[:]
    _cola.extend(entradas)
    _llamadas[0] = 0
    try:
        fn()
    except KeyboardInterrupt as err:
        fallas.append("{}: {}".format(nombre, err))
        return
    except Exception as err:
        fallas.append("{}: excepcion {}".format(nombre, err))
        return
    texto = "\n".join(_buf)
    for e in esperados:
        if e not in texto:
            fallas.append("{}: falta '{}'".format(nombre, e))
    if _cola:
        fallas.append("{}: sobraron entradas {}".format(nombre, _cola))


# ---------- SAT: solvers ----------

caso("recta", S._s_recta, ["1", "2", "3", "8"],
     ["m = 3", "b = y1 - m*x1 = -1", "y = 3x - 1",
      "corte eje x: x = 1/3 = 0.333333",
      "perpendicular: m = -1/3 = -0.333333",
      "distancia = 2*sqrt(10) = 6.32456", "punto medio = (2, 5)"])
caso("recta vertical", S._s_recta, ["2", "1", "2", "5"],
     ["recta vertical: x = 2", "distancia = 4", "punto medio = (2, 3)"])
caso("recta fracciones", S._s_recta, ["0", "1/2", "3", "5/2"],
     ["m = 2/3 = 0.666667", "y = (2/3)x + 1/2"])
caso("recta decimales", S._s_recta, ["0.5", "1", "2.5", "0"],
     ["m = -1/2 = -0.5", "y = (-1/2)x + 5/4"])

caso("sistema 1 sol", S._s_sistema, ["2", "3", "8", "1", "-1", "1"],
     ["x = 11/5 = 2.2", "y = 6/5 = 1.2", "x + y = 17/5 = 3.4"])
caso("sistema ninguna", S._s_sistema, ["1", "1", "1", "2", "2", "5"],
     ["NINGUNA"])
caso("sistema infinitas", S._s_sistema, ["1", "1", "1", "2", "2", "2"],
     ["INFINITAS"])

caso("cuad racional", S._s_cuad, ["1", "-5", "6"],
     ["D = b^2 - 4ac = 1", "x1 = 2", "x2 = 3",
      "vertice = (5/2, -1/4)", "MINIMO y = -1/4",
      "'factored': (x - 2)(x - 3)", "'vertex': (x - 5/2)^2 - 1/4"])
caso("cuad irracional", S._s_cuad, ["2", "-4", "-1"],
     ["D = b^2 - 4ac = 24", "x = (2 +- sqrt(6))/2",
      "x1 = -0.224745", "x2 = 2.22474", "vertice = (1, -3)",
      "'vertex': 2(x - 1)^2 - 3", "producto = c/a = -1/2 = -0.5"])
caso("cuad a negativa", S._s_cuad, ["-1", "2", "3"],
     ["x1 = 3", "x2 = -1", "vertice = (1, 4)", "MAXIMO y = 4",
      "'vertex': -(x - 1)^2 + 4", "'factored': -(x - 3)(x + 1)"])
caso("cuad sin reales", S._s_cuad, ["1", "0", "4"],
     ["D<0: 0 soluciones reales", "'vertex': x^2 + 4"])
caso("cuad raiz doble", S._s_cuad, ["1", "-6", "9"],
     ["D=0: 1 solucion real", "x = 3", "'factored': (x - 3)(x - 3)"])
caso("cuad a irracional neg", S._s_cuad, ["-2", "4", "1"],
     ["x = (2 +- sqrt(6))/2"])

caso("porc de", S._s_porc, ["1", "15", "80"], ["(p/100)*N = 12"])
caso("porc que %", S._s_porc, ["2", "12", "80"], ["(A/B)*100 = 15 %"])
caso("porc cambio", S._s_porc, ["3", "80", "100"], ["cambio = 25 %"])
caso("porc sucesivos", S._s_porc, ["4", "", "20 -20"],
     ["factor total = 24/25 = 0.96", "final = 96",
      "cambio total = -4 %"])
caso("porc original", S._s_porc, ["5", "96", "-20"], ["original = 120"])

caso("estad", S._s_estad, ["3 5 9 5 8"],
     ["n = 5   suma = 30", "media 'mean' = 6", "mediana 'median' = 5",
      "moda 'mode' = 5", "rango = 9 - 3 = 6",
      "desv.est. poblacion = 2.19089", "desv.est. muestra = 2.44949"])
caso("estad par", S._s_estad, ["1, 2, 3, 4"],
     ["mediana 'median' = 5/2 = 2.5", "no hay"])

caso("circulo general", S._s_circulo, ["1", "", "-6", "4", "-12"],
     ["centro (h,k) = (3, -2)", "r^2 = h^2 + k^2 - F = 25", "r = 5",
      "(x - 3)^2 + (y + 2)^2 = 25"])
caso("circulo coef 2", S._s_circulo, ["1", "2", "0", "0", "-10"],
     ["centro (h,k) = (0, 0)", "r = sqrt(5) = 2.23607",
      "x^2 + y^2 = 5"])
caso("arco y sector", S._s_circulo, ["2", "6", "60"],
     ["= 1/6 = 0.166667", "= 2*pi = 6.28319", "= 6*pi = 18.8496",
      "angulo en rad = (1/3)*pi = 1.0472"])

caso("expo", S._s_expo, ["100", "5", "10", "200"],
     ["y = a*b^t = 162.889", "se duplica cada 14.2067 periodos",
      "t = ln(meta/a)/ln(b) = 14.2067"])
caso("expo decae", S._s_expo, ["80", "-50", "3", ""],
     ["y = a*b^t = 10", "baja a la mitad cada 1 periodos"])

caso("triang 3-4-5", S._s_triang, ["3", "4", ""],
     ["c = 5", "angulo A (frente a a) = 36.8699", "sin A = a/c = 0.6"])
caso("triang 30-60-90", S._s_triang, ["1", "", "2"],
     ["b = sqrt(3) = 1.73205", "30-60-90"])
caso("triang 45-45-90", S._s_triang, ["1", "1", ""],
     ["c = sqrt(2) = 1.41421", "45-45-90"])

# ---------- Calculo AP (menu ap) ----------

caso("ap max", lambda: E._ap_corre("2"), ["-x^2+4*x", "0", "5"],
     ["mas alto: y=4 en x=2"])
caso("ap espacio inicial", lambda: E._ap_corre("3"), [" x^3 ", " 2"],
     ["f'(2)  = 12"])
caso("ap riemann", lambda: E._ap_corre("5"), ["x^2", "0", "1", "4"],
     [" trap: 0.34375", "  izq: 0.21875"])
caso("ap integral", lambda: E._ap_corre("4"), ["x^2", "", "0", "3"],
     ["integral = 9"])
caso("ap area", lambda: E._ap_corre("4"), ["x^2", "x", "0", "2"],
     ["area = 1"])
caso("ap particula", lambda: E._ap_corre("8"),
     ["t*t-4", "0", "3", "2", "1"],
     ["desplazamiento: -3", "distancia:      7.66667",
      "pos final:      -1", "la rapidez disminuye"])
caso("ap raiz doble", lambda: E._ap_corre("1"), ["x^2", "-1", "2"],
     ["raices: 0", "min: x=0  y=0", "abs min: y=0 en x=0"])
caso("ap raiz doble corrida", lambda: E._ap_corre("1"), ["(x-1)^2", "0", "3"],
     ["raices: 1", "abs min: y=0 en x=1"])
caso("ap asintota", lambda: E._ap_corre("1"), ["1/(x-1)", "0", "3"],
     ["raices: ninguna", "asintota en x=1", "no hay abs max: sube sin tope",
      "no hay abs min: baja sin tope"])
caso("ap tan", lambda: E._ap_corre("1"), ["tan(x)", "0", "3"],
     ["raices: 0", "asintota en x=1.5708"])
caso("ap sin raiz falsa", lambda: E._ap_corre("1"), ["x^2+1", "-2", "2"],
     ["raices: ninguna", "min: x=0  y=1"])
caso("ap salto no es raiz", lambda: E._ap_corre("1"), ["abs(x)/x", "-1", "2"],
     ["raices: ninguna"])
caso("ap 1/x^2 sin cambio de signo", lambda: E._ap_corre("2"),
     ["1/x^2", "-1", "2"], ["asintota en x=0", "no hay mas alto: sube sin tope",
                            "mas bajo: y=0.25 en x=2"])
caso("ap hueco no es asintota", lambda: E._ap_corre("1"),
     ["sin(x)/x", "-1", "1"], ["raices: ninguna", "abs max"])
caso("ap pico alto no es asintota", lambda: E._ap_corre("2"),
     ["1/(x^2+0.01)", "-1", "1"], ["mas alto: y=100 en x=0"])
caso("ap raiz empinada", lambda: E._ap_corre("1"),
     ["x^3-0.001", "-1", "1"], ["raices: 0.1"])

# ---------- AP: bateria de los revisores (2a ronda) ----------

_AP = [
    ("1", ["tan(x)", "0", "pi"], ["raices: 0, 3.14159", "asintota en x=1.5708"]),
    ("1", ["tan(x)", "0", "pi/2"], ["raices: 0", "asintota en x=1.5708",
                                   "no hay abs max: sube sin tope"]),
    ("1", ["1/(x^2-1)", "-2", "2"], ["asintota en x=-1, 1", "max: x=0  y=-1"]),
    ("1", ["x/(x^2-1)", "-2", "2"], ["raices: 0", "asintota en x=-1, 1", "inflex: 0"]),
    ("1", ["ln(x)", "0", "3"], ["raices: 1", "asintota en x=0",
                               "abs max: y=1.09861 en x=3",
                               "no hay abs min: baja sin tope"]),
    ("1", ["ln(abs(x))", "-2", "2"], ["raices: -1, 1", "asintota en x=0",
                                     "abs max: y=0.693147 en x=-2, 2"]),
    ("1", ["1/x", "0", "1"], ["asintota en x=0", "abs min: y=1 en x=1"]),
    ("1", ["exp(1/x)", "-1", "1"], ["raices: ninguna", "asintota en x=0",
                                   "inflex: -0.5", "no hay abs min: y->0"]),
    ("1", ["sqrt(4-x^2)", "-3", "3"], ["raices: -2, 2", "abs min: y=0 en x=-2, 2",
                                      "abs max: y=2 en x=0"]),
    ("1", ["sqrt(x)", "-1", "2"], ["raices: 0", "abs min: y=0 en x=0"]),
    ("1", ["sqrt(1-x)", "0", "2"], ["raices: 1", "abs min: y=0 en x=1"]),
    ("1", ["sin(x)", "-pi", "pi"], ["raices: -3.14159, 0, 3.14159", "inflex: 0"]),
    ("1", ["cos(x)", "-pi/2", "pi/2"], ["raices: -1.5708, 1.5708"]),
    ("1", ["(x-1)^5", "0", "2"], ["raices: 1", "ni max ni min: x=1  y=0"]),
    ("1", ["x^5-5*x^4+10*x^3-10*x^2+5*x-1", "0", "2"],
     ["raices: 1", "ni max ni min: x=1  y=0"]),
    ("1", ["2*x+1", "-2", "2"], ["raices: -0.5", "abs max: y=5 en x=2"]),
    ("1", ["abs(x)", "-1", "2"], ["raices: 0", "min: x=0  y=0"]),
    ("1", ["x^4", "-1", "1"], ["min: x=0  y=0", "abs max: y=1 en x=-1, 1"]),
    ("1", ["sin(x)*exp(-x)", "0", "25"],
     ["raices: 0, 3.14159, 6.28319, 9.42478, 12.5664, 15.708, 18.8496, 21.9911",
      "min: x=22.7765", "inflex: 1.5708, 4.71239, 7.85398, 10.9956"]),
    ("1", ["3", "0", "1"], ["raices: ninguna", "abs max: y=3 en x=0, 1"]),
    ("1", ["abs(x)/x", "-1", "1"], ["abs max: y=1 en x=1", "abs min: y=-1 en x=-1"]),
    ("1", ["1/(x-1)^2", "0", "3"], ["no hay abs max: sube sin tope",
                                   "abs min: y=0.25 en x=3"]),
    ("1", ["x^2+1e-10", "-1", "1"], ["raices: ninguna"]),
    ("1", ["1/(x^2+1e-10)", "-1", "1"], ["abs max: y=1e+10 en x=0"]),
    ("1", ["(x<1)*(x-2)+(x>=1)*(3-x)", "0", "3"], ["raices: 3", "max: x=1  y=2",
                                                  "abs max: y=2 en x=1"]),
    ("1", ["x^3-3*x", "-2", "2"], ["abs max: y=2 en x=-1, 2",
                                  "abs min: y=-2 en x=-2, 1"]),
    ("1", ["cos(x)", "0", "2*pi"], ["abs max: y=1 en x=0, 6.28319",
                                   "inflex: 1.5708, 4.71239"]),
    ("1", ["sin(x)/x", "-10", "10"], ["no hay abs max: y->1",
                                     "cuando x->0 (no se alcanza)"]),
    ("1", ["x^3", "-3", "3"], ["ni max ni min: x=0  y=0", "inflex: 0"]),
    ("1", ["x^(1/3)", "-1", "1"], ["raices: 0"]),
    ("6", ["(1-cos(x))/x^2", "0"], ["limite = 0.5"]),
    ("6", ["(sin(x)-x)/x^3", "0"], ["limite = -0.166667"]),
    ("6", ["(tan(x)-x)/x^3", "0"], ["limite = 0.333333"]),
    ("6", ["(exp(x)-1-x)/x^2", "0"], ["limite = 0.5"]),
    ("6", ["exp(1/x)", "0"], ["izq: 0", "der: +infinito"]),
    ("6", ["exp(1/x^2)", "0"], ["limite = +infinito"]),
    ("6", ["sqrt(x)", "0"], ["izq: no definida", "der: 0"]),
    ("6", ["log10(x)", "0"], ["der: -infinito"]),
    ("6", ["1/ln(x)", "0"], ["der: 0"]),
    ("6", ["x*ln(x)", "0"], ["der: 0"]),
    ("6", ["x*sin(1/x)", "0"], ["limite = 0"]),
    ("6", ["sin(1/x)", "0"], ["izq: no existe (oscila)"]),
    ("6", ["(1+x)^(1/x)", "0"], ["limite = 2.71828"]),
    ("6", ["(sqrt(x+4)-2)/x", "0"], ["limite = 0.25"]),
    ("6", ["(x^3-8)/(x-2)", "2"], ["limite = 12"]),
    ("6", ["tan(x)", "pi/2"], ["izq: +infinito", "der: -infinito"]),
]
for _op, _ent, _esp in _AP:
    caso("ap " + _op + " " + _ent[0], (lambda o: lambda: E._ap_corre(o))(_op),
         _ent, _esp)


# ---------- AP: bateria de la 3a ronda ----------

_AP3 = [
    ("2", ["1/cos(x)", "-pi/2", "pi/2"], ["no hay mas alto: sube sin tope",
                                         "mas bajo: y=1 en x=0"]),
    ("1", ["tan(x)", "0", "pi/2"], ["abs min: y=0 en x=0"]),
    ("2", ["1/(x-pi)", "pi", "4"], ["mas bajo: y=1.16495 en x=4"]),
    ("2", ["1/(x-sqrt(2))", "0", "sqrt(2)"], ["mas alto: y=-0.707107 en x=0"]),
    ("1", ["8/(x^2+4)", "-5", "5"], ["inflex: -1.1547, 1.1547"]),
    ("1", ["1/(1+exp(-x))", "-6", "5"], ["inflex: 0"]),
    ("1", ["abs(sin(x))", "-1", "7"], ["raices: 0, 3.14159, 6.28319"]),
    ("1", ["abs(x^2-4)", "-3", "3"], ["raices: -2, 2", "min: x=-2  y=0",
                                     "inflex: -2, 2"]),
    ("1", ["abs(x^2-3)", "-2.5", "2.5"], ["raices: -1.73205, 1.73205"]),
    ("1", ["sqrt(abs(x-1))", "-2", "3.5"], ["raices: 1", "abs min: y=0 en x=1"]),
    ("1", ["abs(x-1)+abs(x+1)", "-3", "3"], ["abs min: y=2 en x=-1, 1",
                                            "abs max: y=6 en x=-3, 3"]),
    ("1", ["(x+abs(x))/2", "-2", "2"], ["f = 0 en todo [-2, 0]"]),
    ("1", ["(x-1)^3/(x-1)", "0", "3"], ["raices: ninguna",
                                       "cuando x->1 (no se alcanza)"]),
    ("1", ["(x^2-2*x+1)/(x-1)", "0", "3"], ["raices: ninguna"]),
    ("1", ["(x-1)/(x^2-1)", "1", "3"], ["no hay abs max: y->0.5"]),
    ("1", ["x+1/x", "-100", "100"], ["max: x=-1  y=-2", "min: x=1  y=2"]),
    ("2", ["x^2/(x-1)", "-100", "100"], ["max local en x=0", "min local en x=2"]),
    ("6", ["1/(x-1)-2/(x^2-1)", "1"], ["limite = 0.5"]),
    ("6", ["1/(x^2-x)-1/(x-1)", "1"], ["limite = -1"]),
    ("6", ["1/(x-3)-6/(x^2-9)", "3"], ["limite = 0.166667"]),
    ("6", ["(1-cos(x))/x", "0"], ["limite = 0"]),
    ("1", ["x^2-x/2", "-100", "100"], ["raices: 0, 0.5"]),
    ("1", ["x^3-x/4", "-100", "100"], ["raices: -0.5, 0, 0.5"]),
    ("1", ["x^4-4*x^3+2", "-100", "100"], ["inflex: 0, 2", "min: x=3  y=-25"]),
    ("1", ["x^3-3*x", "-1000", "1000"], ["raices: -1.73205, 0, 1.73205",
                                        "max: x=-1  y=2", "inflex: 0"]),
    ("1", ["exp(1/x)", "-2", "2"], ["raices: ninguna"]),
    ("1", ["x^3", "-0.0005", "0.0005"], ["abs max: y=1.25e-10 en x=0.0005"]),
    ("1", ["x^2*exp(-x^2)", "-6", "6"], ["abs min: y=0 en x=0"]),
    ("6", ["1/x^2", "1000"], ["limite = 1e-06"]),
    ("6", ["exp(-x)", "15"], ["limite = 3.05902e-07"]),
    ("1", ["x^3", "-1.3", "2"], ["ni max ni min: x=0  y=0"]),
    ("1", ["sin(x)^3", "-1", "7"], ["raices: 0, 3.14159, 6.28319",
                                   "ni max ni min: x=6.28319"]),
    ("1", ["(x-1)^3+2", "-1.3", "3"], ["ni max ni min: x=1  y=2", "inflex: 1"]),
    ("1", ["x^5-5*x^4", "-2", "5"], ["raices: 0, 5", "max: x=0  y=0"]),
    ("1", ["x-sin(x)", "-4", "5"], ["raices: 0", "ni max ni min: x=0  y=0"]),
    ("2", ["x^(2/3)", "-8", "1"], ["f no existe en [-8", "ojo: x^(p/q) con x<0"]),
]
for _op, _ent, _esp in _AP3:
    caso("ap3 " + _op + " " + _ent[0], (lambda o: lambda: E._ap_corre(o))(_op),
         _ent, _esp)

caso("ap max con asintota", lambda: E._ap_corre("2"), ["1/(x-1)", "0", "3"],
     ["asintota en x=1", "no hay mas alto"])
caso("ap lim 1/x^2", lambda: E._ap_corre("6"), ["1/x^2", "0"],
     ["limite = +infinito"])
caso("ap lim 1/x", lambda: E._ap_corre("6"), ["1/x", "0"],
     ["izq: -infinito", "der: +infinito", "(no existe bilateral)"])
caso("ap lim sin(x)/x", lambda: E._ap_corre("6"), ["sin(x)/x", "0"],
     ["limite = 1"])
caso("ap lim salto", lambda: E._ap_corre("6"), ["abs(x)/x", "0"],
     ["izq: -1", "der: 1"])
caso("ap lim (x^2-1)/(x-1)", lambda: E._ap_corre("6"), ["(x^2-1)/(x-1)", "1"],
     ["limite = 2"])

# ---------- hojas: formulario AP y SAT completas ----------


def _hojas_ap():
    n = 0
    for t in E.TEMAS:
        E._fo_muestra(t)
        n += len(t[1])
    _buf.append("renglones={}".format(n))


def _hojas_sat():
    n = 0
    for t in S.SAT_TEMAS:
        S._s_muestra(t)
        n += len(t[1])
    _buf.append("renglones={}".format(n))


caso("hojas AP", _hojas_ap, [], ["renglones=431"])
caso("hojas SAT", _hojas_sat, [], ["renglones=528"])

# ---------- IA: el examen de Adrian de punta a punta ----------

_ia_menu = [0]
_ia_si = [0]


def _input_ia(p=""):
    _llamadas[0] += 1
    if _llamadas[0] > 600:
        raise KeyboardInterrupt("demasiados input() en ia")
    if p.strip() == ">" and _buf:
        p = _buf[-1]                   # la pregunta salio en su renglon
    if p[:8] == "enter=si":
        # ("Igual a tu examen? enter=si..." son confirmaciones: enter)
        # como el examen real: 2a actualizacion si; J3 no; estimar no
        _ia_si[0] += 1
        return "" if _ia_si[0] == 1 else "n"
    if "x (ej" in p:
        return "1,2,3,4"
    if "y (ej" in p:
        return "35,50,68,87"
    if "theta0" in p:
        return "5"
    if "theta1" in p:
        return "8"
    if "alfa" in p:
        return "0.02"
    if "Escribe el numero" in p:
        _ia_menu[0] += 1
        return "1" if _ia_menu[0] == 1 else "0"
    return ""                          # enter = si / igual / seguir


def _examen_ia():
    E_NS["input"] = _input_ia
    try:
        E.ia()
    finally:
        E_NS["input"] = _input


caso("ia examen", _examen_ia, [],
     ["668.25", "-35", "-99.25", "5.7", "9.985", "465.23334375",
      "theta0 final = 6.28675", "theta1 final = 11.63725",
      "J disminuyo"])



def _prueba_nval_calc(t):
    try:
        return "%g" % E.nval_calc(t)
    except ValueError:
        return "mal"


def _prueba_nval(t):
    try:
        return str(E.nval(t))
    except ValueError:
        return "mal"

# ---------- FISICA: problema del malabarista (FF_CA1.pdf) ----------

caso("fisica vertical", E.vertical,
     ["7", "1", "1.2", "2", "0.4", "3", "-1.5", "4", "1.5", "0"],
     ["h max = 2.497 m", "t subida = 0.714 s", "t vuelo = 1.427 s",
      "ojo: si redondeas tsub a 0.71 antes: 1.42 s",
      "speed = 7 m/s", "(velocity = -7 m/s, downward)",
      "y = 1.337 m", "v = -4.772 m/s", "going DOWN",
      "going up:   v = +2.801 m/s  (t = 0.428 s)",
      "v^2 (velocity squared)\n    = v0^2-2gy\n    = 7^2-19.62(-1.5)\n    = 78.43 m2/s2",
      "going down: v = -8.856 m/s  (t = 1.616 s)",
      "t total = 1.616 s", "vf = -8.856 m/s"])
caso("fisica vertical cima", E.vertical, ["7", "3", "2.497451580020387", "0"],
     ["it is the top: v = 0"])
caso("fisica vertical no llega", E.vertical, ["7", "3", "3", "0"],
     ["it never gets that high"])
caso("fisica vertical v0 malo", E.vertical, ["-3"], ["v0 debe ser > 0"])
caso("fisica cima mostrada", E.vertical, ["10", "3", "5.097", "0"],
     ["h max = 5.097 m", "it is the top: v = 0 at t = 1.019 s"])
caso("fisica cima exacta", E.vertical, ["29.43", "3", "44.145", "0"],
     ["it is the top: v = 0 at t = 3.0 s"])
caso("fisica t en la cima", E.vertical, ["7", "1", "0.714", "0"],
     ["at the TOP"])
caso("fisica t negativo", E.vertical, ["7", "1", "-1", "1.2", "0"],
     ["t debe ser >= 0", "y = 1.337 m"])
caso("fisica dato completo", E.vertical, ["7", "1", "0.7135", "0"],
     ["(t = t subida exacto = 0.71355759)", "v (velocity)\n    = v0-gt\n    = 7-9.81(0.71355759)\n    = 0.0 m/s",
      "at the TOP"])
caso("fisica d > hmax", E.vertical, ["7", "2", "3", "0"],
     ["ojo: d > hmax", "going down: v = -7.672 m/s"])
caso("fisica d = 0", E.vertical, ["7", "2", "0", "0"],
     ["d = 0: it is the top"])
caso("fisica opcion mala", E.vertical, ["7", "5", "1 ", "1.2", "0"],
     ["opcion no valida", "y = 1.337 m"])
caso("fisica ojo sin colas", E.vertical, ["2.3", "0"],
     ["ojo: si redondeas tsub a 0.23 antes: 0.46 s"])
caso("fisica piso suma", E.vertical, ["1", "4", "10", "0"],
     ["t total = 1.533 s", "= 0.204 s (up and back) + 1.329 s (extra)"])
caso("fisica piso h=0", E.vertical, ["7", "4", "0", "0"],
     ["la otra raiz es t=0"])
caso("fisica t vuelo mostrado", E.vertical, ["10", "1", "2.039", "0"],
     ["back at the release level", "v = -10 m/s"])
caso("fisica d = hmax", E.vertical, ["0.5", "2", "0.013", "0"],
     ["going up:   v = +0.5 m/s  (t = 0.0 s)"])
caso("fisica paso opcion 2 cuadra", E.vertical, ["10", "2", "2", "0"],
     ["t (time)\n    = tsub -+ v/g\n    = 1.019368 -+ 6.2641839/9.81"])
caso("fisica nval sin mantisa", lambda: _buf.append(
         " ".join([_prueba_nval(t) for t in ("e2", "x10^2", ".", "-e5", "2e3")])),
     [], ["mal mal mal mal 2000.0"])
caso("fisica r2 medio arriba", lambda: _buf.append(
         E.r2(0.5095) + " " + E.r2(0.0025) + " " + E.r2(-7.3385)),
     [], ["0.51 0.0025 -7.339"])
caso("fisica rp negativo", E.caida, ["-8", "", "", "30"],
     ["raiz((-8.0)^2+19.62(30.0))", "vf  = 25.546 m/s"])
caso("fisica resultado = procedimiento", E.derrape, ["1", "0.25", "25"],
     ["= (0.25)(9.81)\n    = 2.453", "a = 2.453 m/s2"])
caso("fisica nan", lambda: _buf.append(_prueba_nval("nan") + " " + _prueba_nval("inf")),
     [], ["mal mal"])
caso("fisica t vuelo exacto", E.vertical, ["100", "1", "20.387", "0"],
     ["(t = t vuelo exacto = 20.38736)", "back at the release level"])
caso("fisica derrape mu=0", E.fisica, ["6", "2", "20", "0", "", "0"],
     ["mu debe ser > 0", "Saliste de FISICA"])
caso("fisica graficas 0 puntos", E.fisica, ["3", "2", "", "", "0"],
     ["necesito 2 puntos o mas", "Saliste de FISICA"])
caso("fisica nval **", lambda: _buf.append(
         str(E.nval("3*10**-1")) + " " + str(E.nval("10**3"))
         + " " + str(E.nval("-10^2")) + " " + str(E.nval("2x10^3"))),
     [], ["0.3 1000.0 -100.0 2000.0"])
caso("fisica mrua", E.mrua, ["0", "", "", "0", "", "2", "3", ""],
     ["vf = 6.0 m/s", "x  = 9.0 m"])
caso("fisica r2", lambda: _buf.append(
         E.r2(78.43000000000001) + " " + E.r2(7) + " " + E.r2(1.3368)
         + " " + E.r2(-0.0004) + " " + E.r2(2970024100.046)
         + " " + E.r2(123456789012.345) + " " + E.r2(1e20)),
     [], ["78.43 7.0 1.337 -0.0004 2970024100.046 123456789012.345 1e+20"])

# ---------- AP: bateria de la 4a ronda (ceros planos, saltos, limites) ----------

_AP4 = [
    ("1", ["x^5*(x-3)", "-1", "3.3"], ["raices: 0, 3\n",
                                      "ni max ni min: x=0  y=0\n",
                                      "inflex: 0, 2\n"]),
    ("1", ["x^7-7*x", "-1.3", "1.1"], ["inflex: 0\n"]),
    ("1", ["(x-0.5)^5+x", "-1", "2.3"], ["inflex: 0.5\n"]),
    ("1", ["abs(x^2-3)", "-2.5", "2.5"], ["inflex: -1.73205, 1.73205\n"]),
    ("1", ["x^2*exp(-x)", "0", "50"], ["inflex: 0.585786, 3.41421\n"]),
    ("1", ["x*exp(-x)", "0", "100"], ["max: x=1  y=0.367879", "inflex: 2\n"]),
    ("1", ["cbrt(x-1)+x", "-1", "2.3"], ["inflex: 1\n"]),
    ("1", ["x^2 if x<=1 else 3-x^2", "-1", "2"],
     ["salto en x=1: izq 1, der 2", "no hay abs max: y->2"]),
    ("1", ["abs(x-1)+abs(x+1)-2", "-2.3", "1.7"], ["f = 0 en todo [-1, 1]"]),
    ("1", ["x+50*sqrt(1-x)", "0", "2"], ["abs min: y=1 en x=1"]),
    ("6", ["(exp(x)-1-x-x^2/2)/x^3", "0"], ["limite = 0.166667"]),
    ("6", ["(cos(x)-1+x^2/2)/x^4", "0"], ["limite = 0.0416667"]),
    ("6", ["(1-cos(x))/x^3", "0"], ["(no existe bilateral)"]),
]
for _op, _ent, _esp in _AP4:
    caso("ap4 " + _op + " " + _ent[0], (lambda o: lambda: E._ap_corre(o))(_op),
         _ent, _esp)

# ---------- FISICA: 4a ronda ----------

caso("fisica mrua vf baja", E.mrua, ["0", "", "", "10", "", "-9.81", "", "-5"],
     ["(vf<0: da el menor t >= 0)", "vf = -14.075 m/s", "t  = 2.454 s"])
caso("fisica mrua t negativo", E.mrua, ["0", "", "", "10", "5", "2", "", ""],
     ["OJO: frena", "uso a = -2.0 m/s2", "t  = 2.5 s", "x  = 18.75 m"])
caso("fisica elevador a negativa", E.horizontal, ["2", "70", "-2", "2"],
     ["N (normal force) = m(g - a) = 70.0(9.81-(-2.0))"])
caso("fisica tiempo sin colas", E.conversiones, ["5", "0.1", "1"], ["= 360 s"])
caso("fisica volumen sin colas", E.conversiones, ["6", "0.3", "1"],
     ["= 300 L = 300000 mL"])
caso("fisica inclinado mu", E.inclinado, ["10", "1", "5", "1", "1", "0.3"],
     ["NO desliza", "tan(ang) = 0.1763 <= mu = 0.3"])
caso("fisica divisor negativo", E.mrua, ["0", "", "", "10", "0", "-2", "", ""],
     ["t (time)\n    = (vf-v0)/a\n    = (0.0-10.0)/(-2.0)\n    = 5.0 s"])

# ---------- FISICA v7.2: raiz de MRUA, friccion, a = 0 ----------

caso("fisica mrua 1a vez en x", E.mrua, ["0", "", "", "-10", "", "2", "", "-16"],
     ["(vf<0: da el menor t >= 0)", "(stops: v = 0 at t = 5.0 s, x = -25.0 m)",
      "vf = -6.0 m/s", "t  = 2.0 s"])
caso("fisica mrua espejo", E.mrua, ["0", "", "", "10", "", "-2", "", "16"],
     ["vf = 6.0 m/s", "t  = 2.0 s"])
caso("fisica mrua ambas t<0", E.mrua, ["0", "", "", "10", "", "2", "", "-16"],
     ["OJO: t negativo = datos imposibles", "vf = 6.0 m/s"])
caso("fisica friccion hacia -x", E.mrua, ["0.2", "", "", "-5", "0", "", "", ""],
     ["a (acceleration)\n    = +mu*g (va hacia -x)", "t  = 2.548 s", "x  = -6.371 m"])
caso("fisica friccion -x con t", E.mrua, ["0.2", "", "", "-5", "", "", "1", ""],
     ["vf = -3.038 m/s", "x  = -4.019 m"])
caso("fisica friccion se para", E.mrua, ["0.2", "", "", "5", "", "", "5", ""],
     ["se para en t=|v0|/(mu*g) = 2.548 s", "vf = 0.0 m/s", "x  = 6.371 m"])
caso("fisica friccion imposible", E.mrua, ["0.2", "", "", "5", "-1", "", "", ""],
     ["OJO: con friccion se para en", "t = 2.548 s: datos imposibles"])
caso("fisica mru negativo", E.mrua, ["0", "", "", "-4", "", "0", "", "-8"],
     ["vf = -4.0 m/s", "t  = 2.0 s"])
caso("fisica mru negativo vf", E.mrua, ["0", "", "", "", "-4", "0", "", "-8"],
     ["v0 = -4.0 m/s", "t  = 2.0 s"])
caso("fisica v0 dos opciones", E.mrua, ["0", "", "", "", "-14.0748", "-9.81", "", "-5"],
     ["(tambien sirve v0 = 10.0)", "v0 = -10.0 m/s", "t  = 0.415 s"])
caso("fisica tiempo diminuto", E.conversiones, ["5", "3e-9", "3"],
     ["= 5e-11 min = 8.333333333e-13 h"])

# ---------- 2a mitad de la 4a ronda (revision) ----------

_AP5 = [
    ("1", ["x^2-2.0001*x+10000", "-3", "3"], ["min: x=1.00005"]),
    ("1", ["1000+sin(x)", "-1", "7"], ["min: x=4.71239", "inflex: 0, 3.14159, 6.28319\n"]),
    ("1", ["1000+sin(x)", "0", "7"], ["inflex: 3.14159, 6.28319\n"]),
    ("1", ["(x-0.123456)^4", "-2", "2"], ["raices: 0.123456\n", "min: x=0.123456"]),
    ("1", ["sin(x)^4", "-1", "7"], ["raices: 0, 3.14159, 6.28319\n", "min: x=3.14159"]),
    ("1", ["cos(x)^4", "0", "6.3"], ["raices: 1.5708, 4.71239\n"]),
    ("1", ["(x-e)^4+1", "0", "4"], ["min: x=2.71828"]),
    ("1", ["100+x^5*(x-3)", "-1", "3.3"], ["inflex: 0, 2\n"]),
    ("1", ["1+x^5*(x-3)", "-1", "3.3"], ["inflex: 0, 2\n"]),
    ("1", ["x^9-x", "-1.2", "1.2"], ["inflex: 0\n"]),
    ("1", ["cbrt(x)^2", "-8", "8"], ["min: x=0  y=0"]),
    ("1", ["cbrt(x)^2*(5-x)", "-8", "8"], ["inflex: -1\n"]),
    ("1", ["-x if x>=0 else x-1", "-1", "1"], ["max: x=0  y=0\n"]),
    ("6", ["1/(x^2+1e-6)", "0"], ["limite = 1e+06"]),
]
for _op, _ent, _esp in _AP5:
    caso("ap5 " + _op + " " + _ent[0], (lambda o: lambda: E._ap_corre(o))(_op),
         _ent, _esp)
caso("ap5 cbrt(x)^2 sin inflexion", lambda: E._ap_corre("1"),
     ["cbrt(x)^2", "-8", "8"], [])
if "inflex" in "\n".join(_buf):
    fallas.append("ap5 cbrt(x)^2: inflexion falsa en la cuspide")
caso("ap5 abs(sin(x)) sin inflexion", lambda: E._ap_corre("1"),
     ["abs(sin(x))", "-1", "7"], ["min: x=6.28319  y=0"])
if "inflex" in "\n".join(_buf):
    fallas.append("ap5 abs(sin(x)): inflexion falsa en la esquina")

caso("fisica friccion x y t hacia -x", E.mrua, ["0.2", "", "", "", "", "", "1", "-4.019"],
     ["a (acceleration)\n    = +mu*g (va hacia -x)", "v0 = -5.0 m/s", "vf = -3.038 m/s"])
caso("fisica friccion x y t ya parado", E.mrua, ["0.25", "", "", "", "", "", "3", "3.262"],
     ["se paro antes de t", "v0 = 4.0 m/s", "vf = 0.0 m/s"])
caso("fisica friccion en reposo", E.mrua, ["0.2", "", "", "0", "", "", "2", ""],
     ["la friccion no", "vf = 0, x = 0, a = 0"])
caso("fisica friccion reposo imposible", E.mrua, ["0.2", "", "", "0", "", "", "", "-5"],
     ["datos imposibles"])
caso("fisica friccion para en -x", E.mrua, ["0.2", "", "", "", "0", "", "", "-6.371"],
     ["a (acceleration)\n    = +mu*g (va hacia -x)", "v0 = -5.0 m/s", "t  = 2.548 s"])

# ---------- FISICA v7.3: tiro horizontal (Horizontal_Projectiles.pdf) ----------

caso("fisica horizontal 1", E.proy_horizontal, ["7.6", "30", "", "1", "1.2", "0"],
     ["t  = 2.473 s", "R  = 18.796 m", "vx = 7.6 m/s (constant)",
      "downward: vy = -24.261 m/s", "vf = 25.424 m/s", "x = 9.12 m",
      "y = -7.063 m", "height above the ground = 22.937 m", "|v| = 14.012 m/s"])
caso("fisica horizontal 2", E.proy_horizontal, ["1.5", "2", "", "3", "1/2", "0"],
     ["v0x = v0 = 1.5 m/s", "v0y = 0 m/s", "ax = 0 m/s2", "ay = -9.81 m/s2",
      "t  = 0.639 s", "R  = 0.958 m", "vf = 6.441 m/s", "x = 0.677 m"])
caso("fisica horizontal 3", E.proy_horizontal,
     ["7.6", "", "8.7", "3", "5/4", "3/4", "4", "5", "0"],
     ["h  = 6.428 m", "vf = 13.56 m/s", "va de 0 a 1", "|v| = 12.343 m/s",
      "height above the ground = 4.305 m"])
caso("fisica horizontal 4", E.proy_horizontal, ["12", "45", "", "0"],
     ["t  = 3.029 s", "R  = 36.347 m", "vfy = 29.714 m/s", "vf = 32.045 m/s"])
caso("fisica horizontal 5", E.proy_horizontal,
     ["8", "28", "", "1", "0.5", "1", "1.5", "1", "3", "0"],
     ["vy = -23.438 m/s", "|v| = 9.384 m/s", "y = -11.036 m", "|v| = 16.749 m/s",
      "OJO: ya toco el piso en t = 2.389 s"])

# ---------- FISICA v8.1: caida libre y tiro vertical (8 problemas) ----------

caso("caida 1 tiempo", E.caida, ["0", "", "", "22.7"], ["Time to fall:", "t   = 2.151 s"])
caso("caida 2 tiempo", E.caida, ["0", "", "", "5.2"], ["t   = 1.03 s"])
caso("caida 3 rapidez", E.caida, ["0", "", "", "25.7"],
     ["Speed when it hits the ground:", "vf  = 22.455 m/s"])
caso("caida 4 distancia", E.caida, ["0", "", "1.5", ""], ["h   = 11.036 m"])
caso("vertical 5 posicion", E.vertical, ["14.1", "1", "0.6", "0"], ["y = 6.694 m"])
caso("vertical 6 con tsub", E.vertical, ["", "1", "1.86", "0"],
     ["v0 (initial velocity)\n    = g*tsub\n    = 9.81(1.86)\n    = 18.247 m/s",
      "Maximum height above the release point:", "h max = 16.969 m"])
caso("vertical 6b con hmax", E.vertical, ["", "2", "16.969", "0"], ["t subida = 1.86 s"])
caso("vertical 7 velocidad", E.vertical, ["24", "1", "2.97", "0"],
     ["Velocity at t = 2.97 s:", "v = -5.136 m/s"])
caso("vertical 8 velocidad", E.vertical, ["19.1", "1", "0.6", "0"], ["v = 13.214 m/s"])

# ---------- FISICA v8.2: FF_VL_Projectiles.pdf (worker, 25 m, golfer) ----------

caso("deck worker", E.vertical,
     ["11.2", "1", "2", "2", "1", "4", "5", "0"],
     ["h max = 6.393 m", "t subida = 1.142 s", "t vuelo = 2.283 s",
      "speed = 11.2 m/s", "y = 2.78 m", "going up:   v = +4.429 m/s",
      "t total = 2.666 s"])
caso("deck horizontal 25 m", E.proy_horizontal, ["8.25", "25", "", "1", "1.5", "0"],
     ["t  = 2.258 s", "R  = 18.625 m", "vx = 8.25 m/s", "vy = -22.147 m/s",
      "x = 12.375 m", "y = -11.036 m", "|v| = 16.87 m/s"])
caso("deck golfer", E.proyectil, ["1", "30", "35", "", "1", "1.5", "1", "0.5", "0"],
     ["v0x = 24.575 m/s", "v0y = 17.207 m/s", "hmax = 15.091 m", "t = 3.508 s",
      "R = 86.21 m", "vfy = -17.207 m/s", "vf = 30.0 m/s", "at 35.0 degrees below",
      "|v| = 24.701 m/s", "x = 12.287 m", "y = 7.377 m"])
caso("proyectil desde altura", E.proyectil, ["1", "20", "30", "10", "0"],
     ["t = 2.774 s", "R = 48.043 m", "vfy = -17.21 m/s", "vf = 24.417 m/s",
      "above the ground"])

# ---------- FISICA v8.3: HW_2.4_Newton.pdf ----------

caso("newton carrito empujado", E.horizontal, ["1", "1", "1", "25", "2", "20", "80", "0.15"],
     ["FREE-BODY DIAGRAM", "N = 272.612 N", "f = 40.892 N", "a = 1.371 m/s2"])
caso("newton foco 2 cuerdas", E.equilibrio, ["1", "1", "1", "5", "28", "1", "37", "1"],
     ["Tension in rope A:", "TA = 4.406 N", "TB = 4.871 N",
      "(1) -0.88295 TA + 0.79864 TB = 0", "TA = 0.90451 TB", "1.0265 TB = 5"])
caso("newton foco desde la vertical", E.equilibrio, ["1", "1", "1", "5", "62", "2", "53", "2"],
     ["TA = 4.406 N", "TB = 4.871 N"])
caso("newton esfera", E.equilibrio, ["2", "1", "1", "50", "1", "60"],
     ["T = 100.0 N", "F = 86.603 N"])
caso("newton general esfera", E.equilibrio,
     ["3", "1", "50", "8", "2", "2", "60", "5"],
     ["A = 100.0 N", "B = 86.603 N", "(2) 0.5 A = 50", "= (0 + 0.86603(100))/1"])
caso("newton general foco", E.equilibrio,
     ["3", "1", "5", "8", "2", "1", "28", "1", "1", "37"],
     ["A = 4.406 N", "B = 4.871 N"])

caso("direcciones en palabras", lambda: _buf.append(" ".join(
         ["%g" % E.pedir_angulo("a: ") for _ in range(6)])),
     ["2", "1", "28", "4", "2", "30", "3", "1", "10", "1", "2", "60", "6", "9", "N30E"],
     ["152 300 190 30 180 60"])

# ---------- FISICA v8.7: numeros como se teclean en la Nspire y q = menu ----------

caso("nval grados, menos, coma y cuentas", lambda: _buf.append(" ".join(
         ["%g" % E.nval(x) for x in ("20\u00b0", "\u221220", "20,5", "180-20",
                                     "3/4", "2^3", "20 grados")])),
     [], ["20 -20 20.5 160 0.75 8 20"])
caso("nval rechaza basura", lambda: _buf.append(" ".join(
         [_prueba_nval(x) for x in ("abc", "import os", "2e", "__import__")])),
     [], ["mal mal mal mal"])
caso("q regresa al menu", E.fisica, ["10", "1", "1", "1", "25", "1", "abc", "q", "", "0"],
     ["numero no valido", "q = regresar al menu", "(regresaste al menu)",
      "Saliste de FISICA"])
caso("angulo con simbolo de grados", E.horizontal,
     ["1", "1", "1", "25", "2", "20\u00b0", "80", "0.15"], ["a = 1.371 m/s2"])

# ---------- FISICA v8.8: Newton.pdf (piso, tension, plano inclinado) ----------

_NW = [
    ("piso ej1 a", E.piso_caja, ["1", "1", "20", "1", "30", "100", "0.2"], ["N = 146.2 N", "a = 2.868 m/s2"]),
    ("piso ej2 mu", E.piso_caja, ["2", "1", "50", "1", "30", "250", "0"], ["N = 365.5 N", "mu = 0.5924"]),
    ("piso practica a", E.piso_caja, ["1", "1", "10", "1", "40", "60", "0.25"], ["a = 3.108 m/s2"]),
    ("piso practica F", E.piso_caja, ["3", "1", "500", "1", "30", "0.4", "0"], ["F = 1840.481 N"]),
    ("piso maleta angulo", E.piso_caja, ["4", "1", "20", "1", "35", "20", "0"], ["ang = 55.15 degrees", "N = 167.477 N"]),
    ("tension ej1 masa", E.eq_cuerda_horizontal, ["1", "2", "10", "2", "40"], ["T = 152.617 N", "F = 116.911 N"]),
    ("tension ej2 foco", E.eq_dos_cuerdas, ["1", "1", "10", "30", "1", "45", "1"], ["TA = 7.321 N", "TB = 8.966 N"]),
    ("tension letrero", E.eq_cuerda_horizontal, ["2", "82", "2", "50"], ["T = 127.569 N", "m = 9.962 kg"]),
    ("tension 490 N", E.eq_dos_cuerdas, ["1", "1", "490", "40", "1", "50", "1"], ["TA = 314.966 N", "TB = 375.362 N"]),
    ("tension nina", E.eq_dos_cuerdas, ["1", "1", "200", "30", "1", "60", "1"], ["TA = 100.0 N", "TB = 173.205 N"]),
    ("tension semaforo", E.eq_dos_cuerdas, ["1", "2", "35", "60", "1", "60", "2"], ["TA = 297.35 N", "TB = 171.675 N"]),
    ("rampa ej1 carro", E.inclinado, ["20", "1", "1500", "1", "1", "0.10", "", "80", "", ""],
     ["N = 13827.577 N", "a = 2.433 m/s2", "vf = 19.732 m/s", "t = 8.109 s", "d = 198.441 m"]),
    ("rampa tarea carro", E.inclinado, ["25", "1", "1200", "1", "1", "0.15", "", "50", "", ""],
     ["a = 2.812 m/s2", "vf = 16.77 m/s", "t = 5.963 s", "d = 95.557 m"]),
    ("rampa f dada", E.inclinado, ["30", "1", "3", "1", "2", "1", "", "", ""], ["a = 4.572 m/s2"]),
    ("rampa 70 grados", E.inclinado, ["70", "1", "15", "1", "1", "0.12", "25", "", "3"],
     ["N = 50.328 N", "a = 8.816 m/s2", "v = 51.447 m/s"]),
    ("rampa reposo", E.inclinado, ["30", "2", "100", "3"], ["Fwy = 86.603 N", "N = 86.603 N", "Fwx = 50.0 N", "fs = 50.0 N"]),
    ("rampa empujar F", E.inclinado, ["30", "1", "2", "2", "1", "0", "1", "2", "2", "1", "0.18", "", "", ""], ["F = 16.868 N"]),
    ("rampa tarea 125 N", E.inclinado, ["40", "1", "10", "2", "1", "30", "1", "1", "1", "125", "1", "0.20", "", "", ""],
     ["N = 12.649 N", "a = 4.267 m/s2"]),
]
for _n, _f, _e, _x in _NW:
    caso("newton " + _n, _f, _e, _x)

caso("respuesta con pedazo de la pregunta (Nspire)", lambda: _buf.append(" ".join(
         ["%g" % E.nval_calc(x) for x in ("paralela): 90", "(degrees, 0 si paralela): 0", "> 30", " 12.5 ")])),
     [], ["90 0 30 12.5"])
caso("dato vacio tras la pregunta", lambda: _buf.append(str(E.dato("t time (s, enter si no): "))),
     ["si no): "], ["None"])

caso("pregunta larga en su renglon (fisica)", lambda: _buf.append("v=%g" % E.num("angle of F with the ramp (degrees, 0 si paralela): ")),
     ["30"], ["angle of F with the ramp (degrees, 0 si paralela):", "v=30"])
caso("pregunta larga en su renglon (ap)", lambda: _buf.append("t=" + E._ap_entrada("x" * 40 + ": ")),
     ["abc"], ["x" * 40 + ":", "t=abc"])
caso("pregunta larga en su renglon (ai)", lambda: _buf.append("t=" + E._ai_entrada("Otra x? (escribela o enter=no): ")),
     ["5"], ["Otra x? (escribela o enter=no):", "t=5"])

# ---------- SAT: discriminante con k, recta-parabola, sistema con k ----------

_SATN = [
    ("disc k en b una", S._s_discr_k, ["2", "1", "1", "9"], ["k = +-6"]),
    ("disc k en c ninguna", S._s_discr_k, ["3", "2", "2", "-8"], ["D = 0 cuando k = b^2/(4a) = 8", "k > 8"]),
    ("disc k en a una", S._s_discr_k, ["1", "1", "6", "3"], ["k = 3"]),
    ("disc k en b dos", S._s_discr_k, ["2", "3", "1", "4"], ["k < -4  o  k > 4"]),
    ("disc k en b ninguna irracional", S._s_discr_k, ["2", "2", "1", "5"], ["-2*sqrt(5) < k < 2*sqrt(5)"]),
    ("recta parabola tangente", S._s_recta_parab, ["1", "-4", "5", "2", "-4"],
     ["x^2 - 6x + 9 = 0", "D = 0: se tocan en 1 punto", "(3, 2)"]),
    ("recta parabola dos", S._s_recta_parab, ["1", "0", "0", "1", "2"], ["(-1, 1)", "(2, 4)"]),
    ("recta parabola irracional", S._s_recta_parab, ["1", "0", "0", "1", "1"],
     ["= (1 +- sqrt(5))/2", "(1.61803, 2.61803)"]),
    ("sistema k ninguna", S._s_sistema_k, ["1", "3", "6", "2", "1", "5"],
     ["det(k) = k - 6", "con k = 6: NINGUNA", "con k != 6: 1 solucion"]),
    ("sistema k infinitas", S._s_sistema_k, ["2", "3", "12", "1", "2", "4"], ["con k = 6: INFINITAS"]),
    ("sistema k en c", S._s_sistema_k, ["3", "2", "4", "1", "2", "3"], ["INFINITAS si k = 6", "NINGUNA si k != 6"]),
    ("sistema k siempre una", S._s_sistema_k, ["3", "1", "1", "1", "-1", "1"], ["det != 0: SIEMPRE 1 solucion"]),
    ("valor absoluto", S._s_absoluto, ["2", "-3", "5"], ["x = 4", "x = -1", "suma = 3"]),
    ("valor absoluto negativo", S._s_absoluto, ["1", "2", "-3"], ["NINGUNA solucion"]),
    ("expo 2 puntos", S._s_expo_2p, ["0", "100", "2", "121"], ["y = 100*(1.1)^x", "crece 10% por unidad de x"]),
]
for _n, _f, _e, _x in _SATN:
    caso("sat " + _n, _f, _e, _x)

# ---------- SAT: polinomios, ecuaciones con letras, triangulos especiales ----------

_SATP = [
    ("p(a) residuo", S._s_p_eval, ["2 -3 0 5", "2"], ["p(2) = 9", "(x - 2) NO es factor"]),
    ("factor", S._s_p_eval, ["1 -6 11 -6", "3"], ["p(3) = 0", "(x - 3) SI es factor"]),
    ("sintetica", S._s_p_sintetica, ["1 -6 11 -6", "1"], ["cociente = x^2 - 5x + 6", "residuo = 0"]),
    ("division larga", S._s_p_division, ["1 2 -5 1", "1 0 1"], ["cociente = x + 2", "residuo = -6x - 1"]),
    ("multiplicar", S._s_p_multiplica, ["2 3", "1 -1 1", "1"], ["= 2x^3 + x^2 - x + 3"]),
    ("restar", S._s_p_multiplica, ["3 2 1", "1 5", "3"], ["(3x^2 + 2x + 1) - (x + 5)", "= 3x^2 + x - 4"]),
    ("raices enteras", S._s_p_raices, ["1 -6 11 -6"], ["factorizado: (x - 1)(x - 2)(x - 3)"]),
    ("raices fraccion", S._s_p_raices, ["2 -3 -11 6"], ["x = 1/2 = 0.5", "factorizado: (x + 2)(2x - 1)(x - 3)"]),
    ("raices radical", S._s_p_raices, ["1 0 -2 0"], ["x = 0", "= (0 +- 2*sqrt(2))/2", "factorizado: x(x^2 - 2)"]),
    ("raiz doble", S._s_p_raices, ["1 0 -3 2"], ["x = 1  (multiplicidad 2)", "factorizado: (x + 2)(x - 1)^2"]),
    ("sin racionales", S._s_p_raices, ["1 0 1 1"], ["reales aprox: -0.682328"]),
    ("vieta", S._s_p_vieta, ["2 -3 -11 6"], ["= 3/2 = 1.5", "= -3"]),
    ("identidad desmos", S._s_identidad, ["a/(x-5) + b/(x+4) = (3x+7)/((x-5)(x+4))", "a*b", ""],
     ["a = 22/9 = 2.44444", "b = 5/9 = 0.555556", "a*b = 110/81 = 1.35802"]),
    ("identidad bilineal", S._s_identidad, ["(ax+3)(2x+b) = 6x^2 + 12x + 6", ""], ["a = 3", "b = 2"]),
    ("despejar w", S._s_despeja, ["P = 2l + 2w", "w", "40", "12"], ["w = 8"]),
    ("despejar r con pi", S._s_despeja, ["A = pi r^2", "r", "50"], ["letras: A, r", "r = 3.98942"]),
    ("in terms of", S._s_terminos, ["V = (1/3)pi r^2 h", "h", "3V/(pi r^2)", "V/(3pi r^2)", ""],
     ["SI es correcta", "NO es correcta"]),
    ("45-45-90 hip", S._s_especiales, ["1", "2", "10", ""], ["catetos (legs) = 5*sqrt(2) = 7.07107"]),
    ("30-60-90 largo", S._s_especiales, ["2", "2", "6", ""], ["corto (frente a 30) = 2*sqrt(3) = 3.4641", "hipotenusa = 4*sqrt(3) = 6.9282"]),
    ("30-60-90 hip", S._s_especiales, ["2", "3", "10", ""], ["corto (frente a 30) = 5", "largo (frente a 60) = 5*sqrt(3) = 8.66025"]),
]
for _n, _f, _e, _x in _SATP:
    caso("sat " + _n, _f, _e, _x)

# ---------- SAT: semejanza y altura a la hipotenusa ----------

_SATS = [
    ("altura video", S._s_altura_hip, ["8", "18", "", "", "", ""],
     ["CD = 12", "AB = 26", "AC = 4*sqrt(13) = 14.4222", "BC = 6*sqrt(13) = 21.6333"]),
    ("altura catetos", S._s_altura_hip, ["", "", "", "6", "8", ""],
     ["AD = 18/5 = 3.6", "DB = 32/5 = 6.4", "CD = 24/5 = 4.8", "AB = 10"]),
    ("altura CD y AD", S._s_altura_hip, ["4", "", "6", "", "", ""], ["DB = 9", "AC = 2*sqrt(13) = 7.2111"]),
    ("altura CD y AB dos ordenes", S._s_altura_hip, ["", "", "12", "", "", "26"], ["-- si AD = 18:", "AD = 8"]),
    ("altura AD y BC con raiz", S._s_altura_hip, ["8", "", "", "", "6sqrt(13)", ""], ["DB = 18", "CD = 12"]),
    ("semejantes", S._s_semejantes, ["4", "10", "6", "7/2", ""],
     ["escala k = fig2/fig1 = 5/2 = 2.5", "areas: k^2 = 25/4 = 6.25", "en la figura 2: 15", "en la figura 2: 35/4 = 8.75"]),
]
for _n, _f, _e, _x in _SATS:
    caso("sat " + _n, _f, _e, _x)

caso("sat formulario altura", lambda: _buf.append("\n".join(
         [l for tema in S.SAT_TEMAS for l in tema[1]])), [],
     ["1) altura = cateto1*cateto2/hip", "2) altura = sqrt(x*y), con x=AD,",
      "altura = 2*Area/base  (2A/b)"])
caso("sat formulario area superficial", lambda: _buf.append("\n".join(
         [l for tema in S.SAT_TEMAS for l in tema[1]])), [],
     ["Cilindro: 2*pi*r*h + 2*pi*r^2", "Esfera: 4*pi*r^2",
      "Cono: pi*r*(r + sqrt(h^2+r^2))", "  l*w + l*sqrt((w/2)^2+h^2)",
      "      + w*sqrt((l/2)^2+h^2)"])

caso("sat formulario desmos", lambda: _buf.append("\n".join(
         [l for tema in S.SAT_TEMAS for l in tema[1]])), [],
     ["-- tabla y regresion ~ --",
      "y1~mx1+b   lineal (da m, b, r)", "stdevp(L)  (de poblacion)",
      "media = total(V*C)/total(C)", "1 variable: teclea 3x+5=2x-1",
      "OJO: x, y, r, e, t ya estan"])


def _sat_q_menu():
    S.sat()
    if "Algo fallo" not in "\n".join(_buf):
        _buf.append("regreso limpio al menu")


caso("sat q en un dato regresa al menu", _sat_q_menu,
     ["2", "abc", "q", "0"], ["no entendi", "(q = regresar al menu)",
                              "regreso limpio al menu"])
caso("sat q en una lista regresa al menu", _sat_q_menu,
     ["8", "q", "0"], ["regreso limpio al menu"])
caso("sat rescata el numero pegado a la pregunta",
     lambda: _buf.append("dato=" + S._s_txt(S._s_pide("x1 = "))),
     ["AC): 90"], ["dato=90"])
caso("sat q es letra al despejar", S._s_despeja, ["p = 2q + 3", "q", "7"],
     ["letras: p, q", "q = 2"])

# ---------- FISICA: energia (6.Energy.pdf + Last_practice P8-P10) ----------
_EN = [
    ("pista con f LP9", lambda: E.en_puntos(True), ["15", "5", "5", "30", "2", "5", "3.2", "1", "", ""],
     ["Potential energy at A:", "UA = 735.75 J", "vB = 6.349 m/s", "EmC = 743.25 J", "falta vC o hC",
      "OJO: no queda abajo de hA", "hC = 5.051 m (solo si vC = 0)"]),
    ("pista sin f LP8", lambda: E.en_puntos(False), ["5", "5", "", "2", "3.2", "", ""],
     ["vB = 5.943 m/s", "EmC = 245.25 J"]),
    ("pista Practice 1", lambda: E.en_puntos(True), ["10", "5", "8", "25", "2", "4", "3.2", "2", "", "9.64"],
     ["vB = 8.906 m/s", "hC = 1.996 m"]),
    ("pista f incognita P8", lambda: E.en_puntos(True), ["2000", "0", "20", "", "1", "", "0", "5"],
     ["Wf = -375000.0 J = -3.75x10^5", "falta d: f = |Wf|/d"]),
    ("frenado 900 kg", E.en_frenado, ["900", "20", "30", "", "", ""], ["f = 6000.0 N", "mu = 0.6796"]),
    ("frenado vf Practice 2", E.en_frenado, ["0.75", "2", "1", "", "0.17"], ["vf = 0.815 m/s"]),
    ("frenado d sin m", E.en_frenado, ["", "8", "", "", "0.15", ""], ["Stopping distance:", "d = 21.747 m"]),
    ("rampa piso LP10", E.en_rampa_piso, ["2", "5", "45", "0.2", "", ""], ["v = 8.859 m/s", "d = 20.0 m"]),
    ("rampa piso esquiador sin m", E.en_rampa_piso, ["", "", "200", "10.5", "0.075", "", ""],
     ["v = 20.633 m/s", "d = 289.31 m"]),
    ("punto K a v", E.en_punto, ["8500", "", "5.1x10^5", "57.6"],
     ["v = 10.954 m/s = 39.436 km/h", "U = 4802976.0 J = 4.803x10^6"]),
    ("punto U a h", E.en_punto, ["250", "14.4/3.6", "", "4.9x10^5"], ["h = 199.796 m", "Em = 492000.0 J"]),
    ("cuesta L sin (Practice 3)", lambda: E.en_puntos(True), ["90", "500sin(5)", "", "60", "1", "500", "0"],
     ["vB = 13.723 m/s", "Wf = -30000.0 J"]),
    ("energia perdida", E.en_perdida, ["2000", "0", "20", "", "5", ""], ["Wf = -375000.0 J"]),
    ("energia perdida orden natural", E.en_perdida, ["15", "5", "5", "3.2", "6.347", "5"],
     ["Em0 = 923.25 J", "Wf = -150.237 J"]),
    ("rampa piso angulo malo", E.en_rampa_piso, ["2", "5", "135", "0.2", "", "3"], ["angulo entre 0 y 90"]),
]
for _n, _f, _e, _x in _EN:
    caso("energia " + _n, _f, _e, _x)

# ---------- FISICA: trabajo (5.Work.pdf + Last_practice P6-P7) ----------
caso("trabajo LP6 caja en piso", E.trabajo, ["5", "1", "10", "1", "25", "30", "1", "0.15", "3", "1", ""],
     ["WFext = 64.952", "WFf = -38.52", "Wnet = 26.432", "Wnet = 0 J  (Kf = Ki)", "= 15.637 N"])
caso("trabajo v en otro punto (Work P3)", E.trabajo,
     ["6", "60", "1", "6", "2", "2", "3", "1", "2", "0", "1.5"],
     ["Wnet = 101.949 J", "Velocity after 1.5 m:", "vf = 5.048 m/s"])
caso("trabajo v al final de d", E.trabajo,
     ["6", "60", "1", "6", "2", "2", "3", "1", "2", "0", ""],
     ["Velocity after 2 m:", "vf = 5.829 m/s"])
caso("trabajo Work P4 mueble", E.trabajo, ["6", "32", "1", "15", "2", "2", "2", "29.8", "1", "8.1", ""],
     ["Wnet = 390.239 J"])
caso("trabajo friccion con signo menos", E.trabajo, ["5", "1", "10", "1", "25", "30", "2", "-5", "3", ""],
     ["WFf = -15.0 J", "Wnet = 49.952"])
caso("trabajo angulo con W = F*d", E.trabajo, ["1", "1.5", "0.6", "", "0.9"], ["0.0 degrees"])
caso("trabajo LP7 baul en rampa", E.trabajo,
     ["6", "20", "1", "45", "1", "1", "650", "1", "30", "1", "1", "0.75", "2", "12", ""],
     ["WFext = 19750.293", "WFf = -2363.737"])

# ---------- FISICA: lo que encontro la verificacion independiente ----------
caso("r2 numeros chicos", lambda: _buf.append(
         E.r2(0.0004905) + " " + E.r2(3.35e-5) + " " + E.r2(6e-17) + " " + E.r2(0.012)),
     [], ["0.000491 3.35x10^-5 0.0 0.012"])
caso("hora 1:30 no es 30", lambda: _buf.append(_prueba_nval_calc("1:30") + _prueba_nval_calc("x>3")),
     [], ["mal3"])
caso("miles en la mantisa", lambda: _buf.append("%g" % E.nval("1,200x10^3")), [], ["1.2e+06"])
caso("opcion: un numero con punto no es opcion", E.inclinado,
     ["20", "1", "1500", "1", "0.10", "1", "0.10", "", "80", "", ""],
     ["opcion no valida: escribe 1 a 3", "a = 2.433 m/s2", "vf = 19.732 m/s", "d = 198.441 m"])
caso("opcion: q regresa al menu", E.fisica, ["11", "20", "1", "1500", "q", "", "0"],
     ["(regresaste al menu)", "Saliste de FISICA"])
caso("g: escribir 9.8 lo cambia", lambda: (E.cambia_g(), E.pone_g(9.81)), ["9.8"], ["listo: g = 9.8 m/s2"])
caso("g negativa no", lambda: (E.cambia_g(), E.pone_g(9.81)), ["3", "-9.81"], ["g va positiva"])

# ---------- FISICA: lo que encontro la 2a verificacion (programas partidos) ----------
caso("rampa: mu con signo menos", E.inclinado, ["20", "1", "1500", "1", "1", "-0.10", "", "80", "", ""],
     ["a = 2.433 m/s2", "vf = 19.732 m/s", "d = 198.441 m"])
caso("piso: mu con signo menos", E.horizontal, ["1", "1", "1", "20", "1", "30", "100", "-0.2"],
     ["f = 29.24 N", "a = 2.868 m/s2"])
caso("coma de miles dentro de una cuenta", lambda: _buf.append(
         " ".join(["%g" % E.nval(t) for t in ("1,200/100", "17,000/1000", "250/1,000", "20,5*2", "1,200")])),
     [], ["12 17 0.25 41 1200"])
caso("derrape: mu con signo menos", E.derrape, ["2", "25", "-0.5"], ["d = 63.71 m", "t = 5.097 s"])
caso("derrape: mu = 0", E.derrape, ["2", "25", "0"], ["mu debe ser > 0"])
caso("caida: datos exactos sin v0", E.caida, ["", "29.43", "", "44.145"], ["v0y = 0.0 m/s", "t   = 3.0 s"])
caso("mrua: v0 = 0 despejada no frena", E.mrua, ["0", "", "", "", "", "0.6", "7", "14.7"],
     ["v0 = 0.0 m/s", "vf = 4.2 m/s", "Acceleration:"])
caso("opcion: enter no elige a escondidas", E.horizontal, ["1", "1", "1", "25", "", "2", "20", "80", "0.15"],
     ["opcion no valida: escribe 1 a 2", "a = 1.371 m/s2"])
caso("unidades: el exponente no se hereda", E.fisica,
     ["1", "1", "20", "m2", "cm2", "", "1", "1", "5000", "", "1", "km", "", "0"],
     ["20 m2 = 200,000 cm2", "5000 m = 5 km", "Saliste de FISICA"])
caso("unidades: megalitros", E.conversiones, ["1", "2", "ML", "L"], ["2 ML = 2,000,000 L"])
caso("trabajo: Wnet sin ruido de redondeo", E.trabajo,
     ["6", "25", "1", "2000", "1", "1", "", "1", "15", "1", "1", "0.25", "1", "200"], ["Wnet = 0.0 J"])

# ---------- resultado ----------

if fallas:
    for f in fallas:
        print("FALLA " + f)
    print("{} de {} casos con falla".format(len(fallas), total[0]))
else:
    print("TODO OK: {} casos".format(total[0]))
if _ANCHO:
    print("(ancho {}: el eco se disparo {} veces, {} con dato tecleado)".format(
        _ANCHO, _ecos[0], _ecos[1]))
