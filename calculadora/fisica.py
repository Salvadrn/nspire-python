# fisica - Fisica
# Para la TI-Nspire CX II CAS de Adrian (MicroPython 1.11).
# GENERADO por build.py desde src/fisica.py:
# no lo edites a mano; edita src/ y corre  python3 build.py

from math import *
import sys


# ===================== fisica =====================

# FISICA.PY — Solucionador de mecanica + conversiones
# Para TI-Nspire CX II (Python / MicroPython)
# Notacion del formulario: g suma (abajo positivo en caida)


G = 9.81
GS = "9.81"     # g, 2g y g/2 como salen en los procedimientos
G2S = "19.62"
GHS = "4.905"

def pone_g(g):
    global G, GS, G2S, GHS
    G = g
    GS = "%.8g" % g
    G2S = "%.8g" % (2 * g)
    GHS = "%.8g" % (g / 2)

def cambia_g():
    print("g ahora = " + GS + " m/s2")
    print("1) 9.81   2) 9.8   3) otra")
    r = input("> ").strip()
    if r == "1":
        pone_g(9.81)
    elif r == "2":
        pone_g(9.8)
    elif r == "3":
        pone_g(num("g (m/s2): "))
    print("listo: g = " + GS + " m/s2 en todo")

class AlMenu(Exception):
    # 'q' en cualquier dato: regresa al menu principal
    pass

FUNS = ("sqrt", "raiz", "sin", "cos", "tan", "pi")

def cuenta(s):
    # cuentas: 180-20, 2*pi, 3/4, 2^3, 12/sin(20), sqrt(10), 2sqrt(3)
    # (sin/cos/tan en grados; solo numeros, + - * / ( ) y esas funciones)
    s = s.replace("^", "**")
    t = s
    for f in FUNS:
        t = t.replace(f, "")
    for ch in t:
        if ch not in "0123456789.+-*/()eE":
            raise ValueError("no es numero")
    # multiplicacion implicita: 2sqrt(3), 2(3+1), (1+2)(3)
    u = ""
    for i in range(len(s)):
        if i > 0 and s[i] in "srctp(" and (s[i - 1] in "0123456789.)"):
            u = u + "*"
        u = u + s[i]
    try:
        return float(eval(u, {"pi": pi, "sqrt": sqrt, "raiz": sqrt,
                              "sin": lambda x: sin(radians(x)),
                              "cos": lambda x: cos(radians(x)),
                              "tan": lambda x: tan(radians(x))}))
    except Exception:
        raise ValueError("no es numero")

def comas(s):
    # '1,200' y '89,000,000' = miles (asi escribe la maestra); '20,5' y
    # '0,005' = decimal; con punto y coma ('1,234.5') la coma es de miles
    if "," not in s:
        return s
    if "." in s:
        return s.replace(",", "")
    p = s.lstrip("+-").split(",")
    if p[0].isdigit() and p[0][0] != "0" and len(p[0]) <= 3:
        miles = True
        for q in p[1:]:
            if len(q) != 3 or not q.isdigit():
                miles = False
        if miles:
            return s.replace(",", "")
    return s.replace(",", ".")

def nval(s):
    # acepta 3e-5, 3x10^-5, 4*10^8, 10^-3, 20 grados (con el simbolo de
    # grados), -20 con la tecla (-), 20,5 con coma y cuentas (180-20)
    # (la tecla ^ de la Nspire escribe ** dentro de Python)
    for a, b in (("\u2212", "-"), ("\u2013", "-"), ("\u2014", "-"),
                 ("\u207b", "-"), ("\u00b0", ""), ("\u00ba", ""),
                 ("grados", ""), ("deg", ""),
                 ("\u03c0", "pi"), (" ", "")):
        s = s.replace(a, b)
    s = comas(s)
    for tk in ("x10**", "X10**", "*10**", "x10^", "X10^", "*10^"):
        s = s.replace(tk, "e")
    for pre in ("10**", "10^"):
        r = s.lstrip("-")[len(pre):]
        if s.lstrip("-").startswith(pre) and r.lstrip("+-").isdigit():
            s = s[:len(s) - len(r) - len(pre)] + "1e" + r
    # sin mantisa ('e2', 'x10^2', '.'): MicroPython lo lee como 0.0
    m = s.lstrip("+-").split("e")[0].split("E")[0]
    if m.replace(".", "") == "":
        raise ValueError("falta el numero")
    try:
        v = float(s)
    except ValueError:
        v = cuenta(s)
    if v != v or abs(v) == float("inf"):
        raise ValueError("nan o inf")
    return v

def pide(msg):
    # en la Nspire una pregunta larga en input() se ve mal (el renglon se
    # corta y no se ve lo que escribes): la pregunta va en su renglon y se
    # escribe despues de '> '
    if len(msg) > 28:
        print(msg.rstrip())
        return input("> ")
    return input(msg)

def es_salir(s):
    return s.strip().lower() in ("q", "salir", "menu")

def nval_calc(s):
    # en la Nspire, con una pregunta larga input() puede regresar tambien
    # el pedazo de la pregunta que se paso de renglon ('paralela): 90'):
    # si no se lee, se toma lo que va despues del ultimo ':' o '>'
    try:
        return nval(s)
    except ValueError:
        for c in (":", ">"):
            if c in s:
                return nval(s.rsplit(c, 1)[1])
        raise

def num(msg):
    while True:
        s = pide(msg)
        if es_salir(s.rsplit(":", 1)[-1]):
            raise AlMenu()
        try:
            return nval_calc(s)
        except ValueError:
            print("numero no valido (vale: 20, -3.5, 3e-5)")
            print("q = regresar al menu")

def dato(msg):
    while True:
        s = pide(msg)
        if s.rsplit(":", 1)[-1].strip() == "":
            return None
        if es_salir(s.rsplit(":", 1)[-1]):
            raise AlMenu()
        try:
            return nval_calc(s)
        except ValueError:
            print("numero no valido (vale: 20, -3.5, 3e-5)")
            print("q = regresar al menu")

def sep():
    print("-" * 26)

def tip(t):
    print("* TIP:", t)

def r2(x, n=3):
    # n decimales sin colas tipo 78.43000000000001 de MicroPython; el
    # empujoncito redondea .xxx5 hacia arriba, como la calculadora
    if x == x and abs(x) < 1e12:
        x = round(x + (5e-10 if x > 0 else -5e-10), n)
    if x == 0:
        x = 0.0
    if x != x or abs(x) >= 1e12:
        return str(x)
    s = (("%." + str(n) + "f") % x).rstrip("0")
    if s[-1] == ".":
        s = s + "0"
    return s

def rp(x):
    # negativo entre parentesis en restas y potencias: (-8.0)^2
    s = r2(x)
    return "(" + s + ")" if s[:1] == "-" else s

# nombre en palabras y unidad de cada simbolo de los pasos
NOMBRES = {"t": ("time", "s"), "x": ("distance", "m"),
           "v": ("velocity", "m/s"), "v0": ("initial velocity", "m/s"),
           "vf": ("final velocity", "m/s"), "a": ("acceleration", "m/s2"),
           "R": ("horizontal distance", "m"), "h": ("height", "m"),
           "hmax": ("maximum height", "m"),
           "tsub": ("time to reach max height", "s"),
           "tvuelo": ("total time in the air", "s"),
           "vfy": ("final vertical velocity", "m/s"),
           "vx": ("horizontal velocity", "m/s"),
           "vy": ("vertical velocity", "m/s"),
           "v0y": ("initial vertical velocity", "m/s"),
           "ang": ("angle", "degrees"), "y": ("vertical position", "m"),
           "d": ("distance", "m"), "bajo": ("distance fallen", "m"),
           "N": ("normal force", "N"), "f": ("friction force", "N"),
           "T": ("tension", "N"), "W": ("work", "J"),
           "P": ("power", "W"), "U": ("potential energy", "J"),
           "Ki": ("initial kinetic energy", "J"),
           "Kf": ("final kinetic energy", "J"),
           "Em0": ("initial mechanical energy", "J"),
           "Emf": ("final mechanical energy", "J"),
           "Ff*d": ("energy lost to friction", "J"),
           "W neto": ("net work", "J"),
           "v^2": ("velocity squared", "m2/s2")}

def nombra(s):
    # 't=raiz(2h/g) = 2.473' -> 't (tiempo) = raiz(2h/g) = 2.473 s'
    k = s.find("=")
    if k <= 0:
        return s
    sim = s[:k].strip()
    if sim not in NOMBRES:
        return s
    nom, un = NOMBRES[sim]
    s = sim + " (" + nom + ") = " + s[k + 1:].strip()
    try:
        float(s[s.rfind("= ") + 2:].strip())
        s = s + " " + un
    except ValueError:
        pass
    return s

def partes(s):
    # 'a = b = c' -> ['a', 'b', 'c'] sin cortar dentro de parentesis
    out = []
    prof = 0
    ini = 0
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == "(":
            prof += 1
        elif ch == ")":
            prof -= 1
        elif prof == 0 and s[i:i + 3] == " = ":
            out.append(s[ini:i])
            ini = i + 3
            i += 3
            continue
        i += 1
    out.append(s[ini:])
    return out

def di(*a):
    # un dato a la vez: lo muestra y espera enter (la pantalla es chica);
    # un paso de procedimiento sale con el nombre de su simbolo y cada
    # '=' en su renglon, como en el cuaderno
    if len(a) == 1 and type(a[0]) is str:
        if a[0][:2] == "  ":
            t = nombra(a[0][2:])
            ps = partes(t)
            if len(ps) > 2 and " (" in ps[0]:
                print("  " + ps[0])
                for q in ps[1:-1]:
                    print("    = " + q)
                a = ("    = " + ps[-1],)
            else:
                a = ("  " + t,)
        elif a[0][:15] == "PROCEDIMIENTO: ":
            a = ("PROCEDIMIENTO:  " + nombra(a[0][15:]),)
    print(*a, end=" ")
    input("[enter]")

def proc_print(proc):
    if proc:
        print("PROCEDIMIENTO:")
        for p in proc:
            di("  " + p)

CARD = {"E": 0.0, "ENE": 22.5, "NE": 45.0, "NNE": 67.5,
        "N": 90.0, "NNO": 112.5, "NO": 135.0, "ONO": 157.5,
        "O": 180.0, "OSO": 202.5, "SO": 225.0, "SSO": 247.5,
        "S": 270.0, "SSE": 292.5, "SE": 315.0, "ESE": 337.5,
        "W": 180.0, "NW": 135.0, "SW": 225.0}

def ang_rumbo(s):
    # devuelve angulo estandar (desde +x, antihorario) o None
    s = s.replace(" ", "").upper()
    if s in CARD:
        return CARD[s]
    # formato N30E : desde N, 30 grados hacia E
    if len(s) >= 3 and s[0] in "NS" and s[-1] in "EO" + "W":
        try:
            g = float(s[1:-1])
        except ValueError:
            return None
        base = s[0]
        hacia = "O" if s[-1] == "W" else s[-1]
        if base == "N" and hacia == "E":
            return 90.0 - g
        if base == "N" and hacia == "O":
            return 90.0 + g
        if base == "S" and hacia == "E":
            return 270.0 + g
        if base == "S" and hacia == "O":
            return 270.0 - g
    return None

def pedir_angulo(msg):
    # direccion en palabras -> angulo estandar (desde +x, contra reloj)
    print("  hacia donde apunta?")
    print("  1)arriba-der    2)arriba-izq")
    print("  3)abajo-izq     4)abajo-der")
    print("  5)derecha       6)izquierda")
    print("  7)arriba        8)abajo")
    print("  9)rumbo N30E    0)ya es estandar")
    d = input("  > ").strip()
    if d in ("5", "6", "7", "8"):
        r = {"5": 0.0, "6": 180.0, "7": 90.0, "8": 270.0}[d]
        print("  =", r2(r, 2), "grados estandar")
        return r
    while d == "9":
        s = input("  rumbo (N30E, NE, S...): ")
        if es_salir(s):
            raise AlMenu()
        r = ang_rumbo(s)
        if r is None:
            print("  rumbo no valido")
            continue
        print("  ", s, "=", r2(r, 2), "grados estandar")
        return r
    ref = "1"
    if d in ("1", "2", "3", "4"):
        print("  el angulo se mide desde:")
        print("  1) la horizontal  2) la vertical")
        ref = input("  > ").strip()
    a = num(msg)
    if d in ("1", "2", "3", "4"):
        q = int(d) - 1
        if ref == "2":
            r = [90.0 - a, 90.0 + a, 270.0 - a, 270.0 + a][q]
        else:
            r = [a, 180.0 - a, 180.0 + a, 360.0 - a][q]
    else:
        r = a
    r = r % 360
    print("  =", r2(r, 2), "grados estandar")
    return r

# ---------- 1. VECTORES CONCURRENTES ----------
def vectores():
    tip("cos va con el eje DESDE el que mides el angulo")
    tip("angulo desde +x (E=0 N=90 O=180 S=270) o rumbo N30E")
    n = int(num("Cuantos vectores? "))
    rx = 0.0
    ry = 0.0
    tab = []
    for i in range(n):
        print("Vector", i + 1)
        m = num("  magnitude (N o m): ")
        a = pedir_angulo("  angulo en grados: ")
        x = m * cos(radians(a))
        y = m * sin(radians(a))
        tab.append((i + 1, m, a, x, y))
        rx = rx + x
        ry = ry + y
    sep()
    print("TABLA DE COMPONENTES")
    print("  #   mag    ang     x       y")
    for (i, m, a, x, y) in tab:
        print(" ", i, " ", r2(m, 2), " ", r2(a, 1), " ",
              r2(x, 2), " ", r2(y, 2))
    print("  SUMA          ", r2(rx, 2), " ", r2(ry, 2))
    sep()
    di("Rx =", r2(rx, 3), " Ry =", r2(ry, 3), "(sum of components)")
    r = sqrt(rx * rx + ry * ry)
    ang = degrees(atan2(ry, rx))
    if ang < 0:
        ang = ang + 360
    di("R (resultant) =", r2(r, 3), "(N o m, segun el dato)")
    di("angulo de R =", r2(ang, 2), "grados (cuadrante ok)")
    di("Equilibrante (la anula):", r2(r, 3), "a", r2((ang + 180) % 360, 2), "grados")

# ---------- MRU (velocidad constante) ----------
def mru():
    tip("a=0: solo x = v*t. No uses las formulas de MRUA aqui")
    print("1) v, x o t (deja VACIO lo que buscas)")
    print("2) encuentro de dos moviles")
    op = input("> ")
    if op == "1":
        v = dato("v velocity (m/s): ")
        x = dato("x distance (m): ")
        t = dato("t time (s): ")
        if v is None and x is not None and t is not None and t != 0:
            v = x / t
            di("PROCEDIMIENTO:  v=x/t = " + r2(x) + "/" + rp(t))
        elif x is None and v is not None and t is not None:
            x = v * t
            di("PROCEDIMIENTO:  x=v*t = " + r2(v) + "(" + r2(t) + ")")
        elif t is None and v is not None and x is not None and v != 0:
            t = x / v
            di("PROCEDIMIENTO:  t=x/v = " + r2(x) + "/" + rp(v))
        else:
            print("Dame 2 de los 3 (y sin ceros que dividan)")
            return
        sep()
        di("v =", r2(v, 3), "m/s (constant velocity)")
        di("x =", r2(x, 3), "m (distance)")
        di("t =", r2(t, 3), "s (time)")
    else:
        tip("frente a frente: se suman las rapideces")
        tip("persecucion: se restan")
        x1 = num("posicion inicial de A (m): ")
        v1 = num("velocidad de A (m/s, con signo): ")
        x2 = num("posicion inicial de B (m): ")
        v2 = num("velocidad de B (m/s, con signo): ")
        if v1 == v2:
            print("Misma velocidad: nunca se encuentran (o van juntos)")
            return
        t = (x2 - x1) / (v1 - v2)
        print("PROCEDIMIENTO:")
        di("  x1+v1*t = x2+v2*t  ->  t=(x2-x1)/(v1-v2)")
        di("  t = (" + r2(x2) + "-" + rp(x1) + ")/(" + r2(v1) + "-" + rp(v2) + ")")
        if t < 0:
            print("t negativo: ya se cruzaron antes, revisa signos")
            return
        xe = x1 + v1 * t
        sep()
        di("t =", r2(t, 3), "s (time when they meet)")
        di("x =", r2(xe, 3), "m (position where they meet)")
        di("A recorrio", r2(abs(v1 * t), 3), "m ; B recorrio", r2(abs(v2 * t), 3), "m")

# ---------- 2. MRUA ----------
def mrua():
    tip("escribe lo que TENGAS; deja VACIO (solo enter) lo demas")
    tip("0 si el dato vale cero (reposo); necesito 3 datos")
    tip("si te dan FUERZA en N y masa, sale la a sola (Newton)")
    mu = num("mu friction coefficient (0 si no hay): ")
    F = dato("F applied force in N (enter si no hay): ")
    mm = dato("m mass in kg (enter si no hay): ")
    v0 = dato("v0 initial velocity (m/s): ")
    vf = dato("vf final velocity (m/s): ")
    a = dato("a acceleration (m/s2, con signo): ")
    t = dato("t time (s): ")
    x = dato("x distance (m): ")
    proc = []
    if F is not None and mm is not None and mm > 0 and a is None:
        f = mu * mm * G
        a = (F - f) / mm
        proc.append("f=mu*m*g = " + r2(mu) + "(" + r2(mm) + ")(" + GS + ") = " + r2(f) + " N")
        proc.append("a=(F-f)/m = (" + r2(F) + "-" + rp(f) + ")/" + rp(mm) + " = " + r2(a))
        if a < 0:
            proc.append("F no vence la friccion: revisa si arranca")
    fric = False
    if F is None and mu > 0 and a is None:
        fric = True                   # la friccion va CONTRA la velocidad
        vref = v0 if v0 is not None and v0 != 0 else vf
        if (vref is None or vref == 0) and x is not None:
            vref = x                  # sin v: el signo de x da el sentido
        if v0 == 0:
            # en reposo y sin F la friccion no lo mueve: se queda quieto
            if vf is not None and vf != 0 or x is not None and x != 0:
                sep()
                print("OJO: en reposo y sin F la")
                print("friccion no lo mueve: vf y x = 0")
                di("datos imposibles, revisa")
                return
            sep()
            print("v0 = 0 y sin F: la friccion no")
            print("lo mueve. Queda quieto:")
            di("vf = 0, x = 0, a = 0 (cualquier t)")
            return
        if vref is not None and vref < 0:
            a = mu * G
            proc.append("a=+mu*g (va hacia -x) = (" + r2(mu) + ")(" + GS + ") = " + r2(a))
        else:
            a = -mu * G
            proc.append("a=-mu*g = -(" + r2(mu) + ")(" + GS + ") = " + r2(a))
    t_dato = t
    if fric and v0 is None and vf is None and t is not None and \
            x is not None and abs(x) < 0.5 * mu * G * t * t * (1 - 1e-9):
        # con x y t: si |x| < mu*g*t^2/2 ya se habia parado antes de t
        v0 = sqrt(2 * mu * G * abs(x))
        if x < 0:
            v0 = -v0
        vf = 0.0
        proc.append("|x| < mu*g*t^2/2: se paro antes de t")
        proc.append("v0=raiz(2*mu*g*|x|) = " + r2(v0) + "; vf = 0")
    if fric and v0 is not None and v0 != 0 and t is not None:
        tpar = abs(v0) / (mu * G)
        if t > tpar * (1 + 1e-9):     # la friccion no lo regresa
            proc.append("se para en t=|v0|/(mu*g) = " + r2(tpar) + " s")
            proc.append("despues queda quieto: vf = 0")
            if vf is None:
                vf = 0.0
            if x is None:
                x = v0 * tpar / 2
                proc.append("x=v0*tpar/2 = " + r2(v0) + "(" + r2(tpar) + ")/2 = " + r2(x))
    try:
        for _ in range(3):
            if v0 is not None and a is not None and t is not None:
                if vf is None:
                    vf = v0 + a * t
                    proc.append("vf=v0+a*t = " + r2(v0) + "+(" + r2(a) + ")(" + r2(t) + ") = " + r2(vf))
                if x is None:
                    x = v0 * t + 0.5 * a * t * t
                    proc.append("x=v0t+.5at^2 = " + r2(v0) + "(" + r2(t) + ")+.5(" + r2(a) + ")(" + r2(t) + ")^2 = " + r2(x))
            if v0 is not None and vf is not None and t is not None:
                if a is None:
                    a = (vf - v0) / t
                    proc.append("a=(vf-v0)/t = (" + r2(vf) + "-" + rp(v0) + ")/" + rp(t) + " = " + r2(a))
                if x is None:
                    x = (v0 + vf) / 2 * t
                    proc.append("x=(v0+vf)/2*t = (" + r2(v0) + "+" + rp(vf) + ")/2*" + r2(t) + " = " + r2(x))
            if v0 is not None and vf is not None and a is not None and a != 0:
                if t is None:
                    t = (vf - v0) / a
                    proc.append("t=(vf-v0)/a = (" + r2(vf) + "-" + rp(v0) + ")/" + rp(a) + " = " + r2(t))
                if x is None:
                    x = (vf * vf - v0 * v0) / (2 * a)
                    proc.append("x=(vf^2-v0^2)/2a = " + r2(x))
            if v0 is not None and vf is not None and x is not None and (v0 + vf) != 0:
                if t is None:
                    t = 2 * x / (v0 + vf)
                    proc.append("t=2x/(v0+vf) = 2(" + r2(x) + ")/(" + r2(v0) + "+" + rp(vf) + ") = " + r2(t))
            if v0 is not None and a is not None and x is not None and vf is None:
                v2 = v0 * v0 + 2 * a * x
                if v2 < 0:
                    print("Imposible: vf^2 negativo, revisa datos")
                    return
                rz = sqrt(v2)
                vf, otro = rz, None
                if a == 0:
                    vf = v0                   # MRU: la v no cambia
                elif t is not None:
                    if abs(-rz - v0 - a * t) < abs(rz - v0 - a * t):
                        vf = -rz
                else:
                    # dos raices: la del MENOR t >= 0 (1a vez que llega a x)
                    tp, tm = (rz - v0) / a, (-rz - v0) / a
                    if tm >= -1e-12 and (tp < -1e-12 or tm < tp):
                        vf = -rz
                        if tp >= -1e-12:
                            otro = tp
                    elif tp >= -1e-12 and tm >= -1e-12:
                        otro = tm
                proc.append("vf=raiz(v0^2+2ax) = raiz(" + rp(v0) + "^2+2(" + r2(a) + ")(" + r2(x) + ")) = " + r2(vf))
                if vf < 0 and a != 0:
                    proc.append("(vf<0: da el menor t >= 0)")
                if otro is not None and rz > 0 and not fric:
                    proc.append("(pasa otra vez por x en t=" + r2(otro) + ")")
            if v0 is not None and t is not None and x is not None and t != 0:
                if a is None:
                    a = 2 * (x - v0 * t) / (t * t)
                    proc.append("a=2(x-v0t)/t^2 = " + r2(a))
            if vf is not None and a is not None and t is not None and v0 is None:
                v0 = vf - a * t
                proc.append("v0=vf-a*t = " + r2(vf) + "-(" + r2(a) + ")(" + r2(t) + ") = " + r2(v0))
            if vf is not None and t is not None and x is not None and v0 is None and t != 0:
                v0 = 2 * x / t - vf
                proc.append("v0=2x/t-vf = " + r2(v0))
            if a is not None and t is not None and x is not None and v0 is None and t != 0:
                v0 = (x - 0.5 * a * t * t) / t
                proc.append("v0=(x-.5at^2)/t = " + r2(v0))
            if vf is not None and a is not None and x is not None and v0 is None:
                v2 = vf * vf - 2 * a * x
                if v2 < 0:
                    print("Imposible: v0^2 negativo, revisa datos")
                    return
                rz = sqrt(v2)
                v0 = rz
                if a == 0:
                    v0 = vf                   # MRU: la v no cambia
                elif t is not None:
                    if abs(vf + rz - a * t) < abs(vf - rz - a * t):
                        v0 = -rz
                else:
                    # primero el signo de vf (no se da la vuelta); t >= 0
                    ops = [rz, -rz] if vf >= 0 else [-rz, rz]
                    v0 = ops[0]
                    for c in ops:
                        if (vf - c) / a >= -1e-12:
                            v0 = c
                            break
                proc.append("v0=raiz(vf^2-2ax) = " + r2(v0))
                if a != 0 and t is None and rz > 0 and not fric \
                        and (vf + v0) / a >= -1e-12:
                    proc.append("(tambien sirve v0 = " + r2(-v0) + ")")
    except ZeroDivisionError:
        print("Division entre cero: si a=0 es MRU, usa x=v*t")
        return
    faltan = [n for n, z in [("v0",v0),("vf",vf),("a",a),("t",t),("x",x)] if z is None]
    if faltan:
        print("Me faltan datos, no pude despejar:", faltan)
        print("Da al menos 3 de las 5 magnitudes")
        return
    sep()
    proc_print(proc)
    sep()
    if t < 0:
        print("OJO: t negativo = datos imposibles")
        di("revisa los signos de v0, vf y a")
    elif fric and t_dato is None and v0 != 0 and \
            t > abs(v0) / (mu * G) * (1 + 1e-9):
        print("OJO: con friccion se para en")
        di("t = " + r2(abs(v0) / (mu * G)) + " s: datos imposibles")
    di("v0 =", r2(v0, 3), "m/s (initial velocity)")
    di("vf =", r2(vf, 3), "m/s (final velocity)")
    di("a  =", r2(a, 3), "m/s2 (acceleration)")
    di("t  =", r2(t, 3), "s (time)")
    di("x  =", r2(x, 3), "m (distance)")

# ---------- 3. MRUA + FRICCION (derrape) ----------
def derrape():
    tip("la masa se cancela: a = mu*g siempre")
    print("1) v0 desde huella (mu, d)")
    print("2) distancia de alto (v0, mu)")
    op = input("> ")
    if op == "1":
        mu = num("mu friction coefficient: "); d = num("d skid mark length (m): ")
        v0 = sqrt(2 * mu * G * d)
        print("PROCEDIMIENTO:")
        di("  a=mu*g = (" + r2(mu) + ")(" + GS + ") = " + r2(mu * G))
        di("  v0=raiz(2*mu*g*d) = raiz(2(" + r2(mu) + ")(" + GS + ")(" + r2(d) + "))")
        di("a =", r2(mu * G, 3), "m/s2 (braking acceleration)")
        di("v0 (velocity when the skid starts) =", r2(v0, 3), "m/s =", r2(v0 * 3.6, 1), "km/h")
    else:
        v0 = num("v0 initial velocity (m/s): "); mu = num("mu friction coefficient: ")
        print("PROCEDIMIENTO:")
        di("  d=v0^2/(2*mu*g) = " + rp(v0) + "^2/(2(" + r2(mu) + ")(" + GS + "))")
        di("  t=v0/(mu*g)")
        di("d =", r2(v0 * v0 / (2 * mu * G), 3), "m (stopping distance)")
        di("t =", r2(v0 / (mu * G), 3), "s (stopping time)")

# ---------- 4. CAIDA LIBRE (abajo positivo) ----------
def caida():
    tip("abajo es +; se suelta: v0y=0; sube: v0y NEGATIVA")
    tip("escribe lo que tengas; VACIO lo demas (2 datos minimo)")
    v0 = dato("v0y initial vertical velocity (m/s): ")
    vf = dato("vf final velocity (m/s): ")
    t = dato("t time (s): ")
    h = dato("h height it falls (m): ")
    proc = []
    for _ in range(3):
        if v0 is not None and t is not None:
            if vf is None:
                vf = v0 + G * t
                proc.append("vf=v0+g*t = " + r2(v0) + "+" + GS + "(" + r2(t) + ") = " + r2(vf))
            if h is None:
                h = v0 * t + 0.5 * G * t * t
                proc.append("h=v0t+.5gt^2 = " + r2(v0) + "(" + r2(t) + ")+" + GHS + "(" + r2(t) + ")^2 = " + r2(h))
        if v0 is not None and h is not None and vf is None:
            v2 = v0 * v0 + 2 * G * h
            if v2 < 0:
                print("Imposible: revisa datos")
                return
            vf = sqrt(v2)
            proc.append("vf=raiz(v0^2+2gh) = raiz(" + rp(v0) + "^2+" + G2S + "(" + r2(h) + ")) = " + r2(vf))
        if v0 is not None and vf is not None:
            if t is None:
                t = (vf - v0) / G
                proc.append("t=(vf-v0)/g = (" + r2(vf) + "-(" + r2(v0) + "))/" + GS + " = " + r2(t))
            if h is None:
                h = (vf * vf - v0 * v0) / (2 * G)
                proc.append("h=(vf^2-v0^2)/2g = " + r2(h))
        if vf is not None and t is not None and v0 is None:
            v0 = vf - G * t
            proc.append("v0=vf-g*t = " + r2(vf) + "-" + GS + "(" + r2(t) + ") = " + r2(v0))
        if vf is not None and h is not None and v0 is None:
            v2 = vf * vf - 2 * G * h
            if v2 < 0:
                print("Imposible: vf^2 < 2gh, revisa datos")
                return
            v0 = sqrt(v2)
            proc.append("v0=raiz(vf^2-2gh) = " + r2(v0) + " (se tomo +)")
        if t is not None and h is not None and v0 is None and t != 0:
            v0 = (h - 0.5 * G * t * t) / t
            proc.append("v0=(h-" + GHS + "t^2)/t = " + r2(v0))
    faltan = [n for n, z in [("v0y",v0),("vf",vf),("t",t),("h",h)] if z is None]
    if faltan:
        print("Me faltan datos:", faltan, "- da al menos 2")
        return
    sep()
    proc_print(proc)
    sep()
    print("Initial velocity (dropped = 0):")
    di("v0y =", r2(v0, 3), "m/s")
    print("Speed when it hits the ground:")
    di("vf  =", r2(vf, 3), "m/s")
    print("Time to fall:")
    di("t   =", r2(t, 3), "s")
    print("Distance fallen (height):")
    di("h   =", r2(h, 3), "m")
    if v0 < 0:
        di("subio", r2(v0 * v0 / (2 * G), 3), "m antes de caer")

# ---------- 5. LANZAMIENTO VERTICAL ----------
def r6(x):
    # datos y pasos intermedios completos, sin recortar a 3 decimales
    if abs(x) < 1e-12:
        x = 0.0
    return "%.8g" % x

def vert_nivel(v0, y, proc):
    # v y tiempos al pasar por la altura y (arriba +, y=0 en la salida)
    hm = v0 * v0 / (2 * G)
    ts = v0 / G
    if abs(y - hm) < 0.0005:
        proc.append("y = hmax = v0^2/2g = " + r2(hm))
        proc_print(proc)
        sep()
        print("Velocity at that height:")
        di("es la cima: v = 0 en t =", r2(ts), "s")
        return
    v2 = v0 * v0 - 2 * G * y
    proc.append("v^2=v0^2-2gy = " + r6(v0) + "^2-" + G2S + "(" + r6(y) + ") = " + r6(v2))
    if v2 < 0:
        proc_print(proc)
        sep()
        di("NO llega a esa altura (max height =", r2(hm), "m)")
        return
    v = sqrt(v2)
    proc.append("v=raiz(" + r6(v2) + ") = " + r2(v))
    proc.append("t=(v0 -+ v)/g = (" + r6(v0) + " -+ " + r6(v) + ")/" + GS)
    proc_print(proc)
    sep()
    t1 = (v0 - v) / G
    t2 = (v0 + v) / G
    print("Velocity at y =", r6(y), "m")
    print("(v = velocity, t = time):")
    if y >= 0:
        di("subiendo: v = +" + rp(v), "m/s  (t =", r2(t1), "s)")
    di("bajando:  v = -" + rp(v), "m/s  (t =", r2(t2), "s)")
    print("Speed:")
    di("rapidez =", r2(v), "m/s")

def vertical():
    tip("arriba es +; y=0 donde sale; en la cima v=0 pero a=g")
    v0 = dato("v0 initial velocity upward (m/s, enter si no lo tienes): ")
    pre = ""
    if v0 is None:
        print("Sin v0: que dato tienes?")
        print("1) time to reach max height")
        print("2) maximum height")
        print("3) total time in the air")
        o = input("> ").strip()
        if o == "1":
            q = num("tsub time to reach max height (s): ")
            v0 = G * q
            pre = "v0 (initial velocity) = g*tsub = " + GS + "(" + r6(q) + ") = " + r2(v0) + " m/s"
        elif o == "2":
            q = num("hmax maximum height (m): ")
            v0 = sqrt(2 * G * q) if q > 0 else 0.0
            pre = "v0 (initial velocity) = raiz(2g*hmax) = raiz(" + G2S + "(" + r6(q) + ")) = " + r2(v0) + " m/s"
        elif o == "3":
            q = num("total time in the air (s): ")
            v0 = G * q / 2
            pre = "v0 (initial velocity) = g*tvuelo/2 = " + GS + "(" + r6(q) + ")/2 = " + r2(v0) + " m/s"
        else:
            print("opcion no valida")
            return
    if v0 <= 0:
        print("v0 debe ser > 0 (si solo se suelta: Caida libre)")
        return
    hm = v0 * v0 / (2 * G)
    ts = v0 / G
    tv = 2 * v0 / G
    print("PROCEDIMIENTO:")
    if pre:
        di("  " + pre)
    di("  hmax=v0^2/2g = " + r6(v0) + "^2/" + G2S + " = " + r2(hm))
    di("  tsub=v0/g = " + r6(v0) + "/" + GS + " = " + r2(ts))
    di("  tvuelo=2v0/g = 2(" + r6(v0) + ")/" + GS + " = " + r2(tv))
    sep()
    print("Maximum height above the release point:")
    di("h max =", r2(hm), "m")
    print("Time to reach that height:")
    di("t subida =", r2(ts), "s")
    print("Total time in the air (caught at the")
    print("same level it was thrown):")
    di("t vuelo =", r2(tv), "s")
    ta = 2 * float(r2(ts, 2))
    if r2(tv, 2) != r2(ta, 2):
        di("  ojo: si redondeas tsub a", r2(ts, 2), "antes:", r2(ta, 2), "s")
    print("Speed when it falls back to the level")
    print("of the release point:")
    di("regresa con", r6(v0), "m/s hacia abajo")
    while True:
        sep()
        print("MAS del mismo tiro (v0=" + r6(v0) + "):")
        print("1) donde esta en un tiempo t")
        print("2) v a d metros ANTES de hmax")
        print("3) v y t a una altura y")
        print("4) t al piso X m DEBAJO")
        print("0) listo")
        op = input("> ").strip()
        if op == "0":
            return
        if op not in ("1", "2", "3", "4"):
            print("opcion no valida (0 = listo)")
            continue
        sep()
        if op == "1":
            t = num("t time (s): ")
            while t < 0:
                print("t debe ser >= 0 (cuenta desde que lo lanza)")
                t = num("t time (s): ")
            # si teclea el t de subida o de vuelo que se mostro (recortado a
            # 3 decimales), se usa el exacto y el procedimiento lo dice
            tol = min(0.0005, 0.25 * ts)
            nota = ""
            if t != ts and abs(t - ts) < tol:
                t, nota = ts, "t = t subida exacto"
            elif t != tv and abs(t - tv) < tol:
                t, nota = tv, "t = t vuelo exacto"
            y = v0 * t - 0.5 * G * t * t
            v = v0 - G * t
            print("PROCEDIMIENTO:")
            if nota:
                print("  (" + nota + " = " + r6(t) + ")")
            di("  y=v0t-.5gt^2 = " + r6(v0) + "(" + r6(t) + ")-" + GHS + "(" + r6(t) + ")^2 = " + r2(y))
            di("  v=v0-gt = " + r6(v0) + "-" + GS + "(" + r6(t) + ") = " + r2(v))
            sep()
            print("Where is the ball at t =", r6(t), "s?")
            if t == tv:
                print("y = 0 m: de vuelta al nivel de salida")
                di("v =", "-" + r6(v0), "m/s (velocity, going down)")
                continue
            di("y =", r2(y), "m (above the release point)")
            if y < -0.0005:
                print("  negativo: ya esta DEBAJO de donde salio")
            if t == ts:
                di("v = 0 m/s: esta en la CIMA (y = hmax)")
            else:
                print("Velocity at t =", r6(t), "s:")
                di("v =", r2(v), "m/s (velocity; - = going down)")
                if v > 0:
                    print("  + : va SUBIENDO")
                else:
                    print("  - : va BAJANDO")
            if t > tv:
                print("  ojo: t > t vuelo; solo si cae mas abajo")
        elif op == "2":
            tip("'antes de llegar' a hmax = va SUBIENDO (+)")
            d = abs(num("d metros antes de hmax (m): "))
            if d < 0.0005:
                di("d = 0: es la cima: v = 0 en t =", r2(ts), "s")
                continue
            if abs(d - hm) < 0.0005:
                d = hm      # d = hmax: es el punto de salida (y = 0)
            v = sqrt(2 * G * d)
            t1 = ts - v / G
            t2 = ts + v / G
            print("PROCEDIMIENTO:")
            print("  desde la cima cae d: v=raiz(2gd)")
            di("  v=raiz(" + G2S + "(" + r6(d) + ")) = " + r2(v))
            di("  t=tsub -+ v/g = " + r6(ts) + " -+ " + r6(v) + "/" + GS)
            sep()
            print("Height (" + r6(d) + " m short of max height):")
            di("y = hmax-d =", r2(hm - d), "m")
            print("Velocity there (v = velocity, t = time):")
            if d > hm + 0.0005:
                print("  ojo: d > hmax: queda DEBAJO de la")
                print("  salida; ahi nunca pasa subiendo")
            else:
                di("subiendo: v = +" + rp(v), "m/s  (t =", r2(t1), "s)")
            di("bajando:  v = -" + rp(v), "m/s  (t =", r2(t2), "s)")
        elif op == "3":
            y = num("y height above the release point (m, - si abajo): ")
            vert_nivel(v0, y, [])
        else:
            h = abs(num("cuantos m DEBAJO de la salida: "))
            v = sqrt(v0 * v0 + 2 * G * h)
            t = (v0 + v) / G
            print("PROCEDIMIENTO:")
            print("  llega a y=-h: -h = v0t-" + GHS + "t^2")
            di("  " + GHS + "t^2-" + r6(v0) + "t-" + r6(h) + " = 0")
            print("  t=(v0+raiz(v0^2+2gh))/g")
            di("   =(" + r6(v0) + "+raiz(" + r6(v0) + "^2+" + G2S + "(" + r6(h) + ")))/" + GS)
            sep()
            print("Total time when it reaches the floor:")
            print("t total =", r2(t), "s (from the throw)")
            extra = float(r2(t)) - float(r2(tv))
            di("  =", r2(tv), "s de vuelo +", r2(extra), "s de mas")
            print("Velocity when it reaches the floor:")
            di("v al llegar = -" + rp(v), "m/s (downward)")
            if h > 0:
                tip("la otra raiz de t sale negativa: se descarta")
            else:
                tip("h=0: la otra raiz es t=0 (el lanzamiento)")

# ---------- 6. PROYECTILES ----------
def proyectil():
    print("1) con angulo (del piso o de una altura)")
    print("2) horizontal (sale de una altura)")
    sub = input("> ")
    if sub == "2":
        proy_horizontal()
        return
    tip("45 da alcance max; complementarios empatan")
    tip("arriba es +; angulo negativo = lanzado hacia abajo")
    v0 = num("v0 initial velocity (m/s): ")
    a = num("launch angle above the horizontal (degrees): ")
    h = dato("h launch height above the ground (m, enter = 0): ")
    if h is None:
        h = 0.0
    if v0 <= 0 or h < 0 or abs(a) >= 90:
        print("v0 > 0, h >= 0 y angulo entre -90 y 90")
        return
    vx = v0 * cos(radians(a))
    vy = v0 * sin(radians(a))
    raiz_ = sqrt(vy * vy + 2 * G * h)
    t = (vy + raiz_) / G
    R = vx * t
    vfy = vy - G * t
    vf = sqrt(vx * vx + vfy * vfy)
    angf = degrees(atan2(-vfy, vx))
    print("PROCEDIMIENTO:")
    di("  v0x (initial horizontal velocity) = v0*cos(" + r6(a) + ") = " + r6(v0) + "cos(" + r6(a) + ") = " + r2(vx) + " m/s")
    di("  v0y (initial vertical velocity) = v0*sin(" + r6(a) + ") = " + r6(v0) + "sin(" + r6(a) + ") = " + r2(vy) + " m/s")
    if vy > 0:
        di("  tsub (time to reach max height) = v0y/g = " + r6(vy) + "/" + GS + " = " + r2(vy / G) + " s")
        di("  hmax (maximum height) = v0y^2/2g = " + r6(vy) + "^2/" + G2S + " = " + r2(vy * vy / (2 * G)) + " m")
    if h == 0:
        di("  t (time in the air) = 2v0y/g = 2(" + r6(vy) + ")/" + GS + " = " + r2(t) + " s")
    else:
        di("  t (time in the air) = (v0y+raiz(v0y^2+2gh))/g = (" + r6(vy) + "+raiz(" + rp(vy) + "^2+" + G2S + "(" + r6(h) + ")))/" + GS + " = " + r2(t) + " s")
    di("  R (total horizontal distance) = v0x*t = " + r6(vx) + "(" + r6(t) + ") = " + r2(R) + " m")
    di("  vfy (final vertical velocity) = v0y-g*t = " + r6(vy) + "-" + GS + "(" + r6(t) + ") = " + r2(vfy) + " m/s")
    di("  vf (resultant velocity at impact) = raiz(v0x^2+vfy^2) = raiz(" + r6(vx) + "^2+" + rp(vfy) + "^2) = " + r2(vf) + " m/s")
    di("  ang (angle below the horizontal) = atan(|vfy|/v0x) = " + r2(angf, 2) + " degrees")
    sep()
    print("WHEN IT IS LAUNCHED (t = 0):")
    print("Initial velocity in the horizontal axis:")
    di("v0x =", r2(vx, 3), "m/s")
    print("Initial velocity in the vertical axis:")
    di("v0y =", r2(vy, 3), "m/s")
    print("Maximum height reached by the ball:")
    if vy > 0:
        hm = vy * vy / (2 * G)
        if h > 0:
            print("hmax =", r2(hm, 3), "m above the launch point")
            di("  =", r2(h + hm, 3), "m above the ground")
        else:
            di("hmax =", r2(hm, 3), "m")
        print("Time to reach the maximum height:")
        di("tsub =", r2(vy / G, 3), "s")
    else:
        di("hmax =", r2(h, 3), "m (sale bajando: lo mas alto es la salida)")
    print("Time the ball is in the air:")
    di("t =", r2(t, 3), "s")
    print("Total horizontal distance traveled:")
    di("R =", r2(R, 3), "m")
    print("AT IMPACT:")
    print("Final velocity in the horizontal axis:")
    di("vx =", r2(vx, 3), "m/s (no cambia)")
    print("Final velocity in the vertical axis:")
    di("vfy =", r2(vfy, 3), "m/s (downward)")
    print("Resultant velocity at the instant it")
    print("strikes the ground:")
    print("vf =", r2(vf, 3), "m/s")
    di("  at", r2(angf, 2), "degrees below the horizontal")
    print("Acceleration (the whole time):")
    di("ax = 0, ay = -" + GS + " m/s2")
    proy_ang_mas(vx, vy, h, t)

def proy_ang_mas(vx, vy, h, tc):
    # el mismo tiro con angulo en un tiempo t (arriba +, y=0 en la salida)
    while True:
        sep()
        print("MAS del mismo tiro:")
        print("1) x, y, v en un tiempo t")
        print("0) listo")
        op = input("> ").strip()
        if op == "0":
            return
        if op != "1":
            print("opcion no valida (0 = listo)")
            continue
        sep()
        t = num("t time (s): ")
        if t < 0:
            print("t debe ser >= 0 (cuenta desde que sale)")
            continue
        x = vx * t
        y = vy * t - 0.5 * G * t * t
        vyt = vy - G * t
        v = sqrt(vx * vx + vyt * vyt)
        ang = degrees(atan2(abs(vyt), vx))
        print("PROCEDIMIENTO:")
        di("  x (horizontal position) = v0x*t = " + r6(vx) + "(" + r6(t) + ") = " + r2(x) + " m")
        di("  y (vertical position) = v0y*t-.5gt^2 = " + r6(vy) + "(" + r6(t) + ")-" + GHS + "(" + r6(t) + ")^2 = " + r2(y) + " m")
        di("  vx (horizontal velocity) = v0x = " + r2(vx) + " m/s (no cambia)")
        di("  vy (vertical velocity) = v0y-g*t = " + r6(vy) + "-" + GS + "(" + r6(t) + ") = " + r2(vyt) + " m/s")
        di("  v (magnitude of the velocity) = raiz(vx^2+vy^2) = raiz(" + r6(vx) + "^2+" + rp(vyt) + "^2) = " + r2(v) + " m/s")
        sep()
        if t > tc * (1 + 1e-9):
            print("OJO: ya toco el piso en t =", r2(tc), "s")
            di("  (estos numeros siguen la parabola)")
        print("Position at t =", r6(t), "s:")
        print("x =", r2(x), "m (horizontal)")
        if h > 0:
            print("y =", r2(y), "m (from the launch point)")
            di("  height above the ground =", r2(h + y), "m")
        else:
            di("y =", r2(y), "m (vertical)")
        print("Velocity components:")
        print("vx =", r2(vx), "m/s (no cambia)")
        di("vy =", r2(vyt), "m/s", "(going up)" if vyt > 0 else "(going down)" if vyt < 0 else "(at the top)")
        print("Magnitude of the velocity:")
        print("|v| =", r2(v), "m/s")
        di("  at", r2(ang, 2), "degrees", "above" if vyt > 0 else "below", "the horizontal")

def proy_horizontal():
    tip("sale HORIZONTAL: v0y=0; el tiempo lo manda la altura")
    tip("dame 2 de: v0, h, R (vacio lo que no tengas)")
    v0 = dato("v0 initial horizontal velocity (m/s): ")
    h = dato("h height (m): ")
    R = dato("R horizontal distance it travels (m): ")
    proc = []
    if h is not None and (v0 is not None or R is not None):
        t = sqrt(2 * h / G)
        proc.append("t=raiz(2h/g) = raiz(2(" + r6(h) + ")/" + GS + ") = " + r2(t))
        if v0 is None:
            v0 = R / t
            proc.append("v0=R/t = " + r2(R) + "/" + r6(t) + " = " + r2(v0))
        if R is None:
            R = v0 * t
            proc.append("R=v0*t = " + r2(v0) + "(" + r6(t) + ") = " + r2(R))
    elif v0 is not None and R is not None:
        if v0 == 0:
            print("v0=0 no es tiro horizontal (cae vertical)")
            return
        t = R / v0
        proc.append("t=R/v0 = " + r2(R) + "/" + rp(v0) + " = " + r2(t))
        h = 0.5 * G * t * t
        proc.append("h=.5gt^2 = " + GHS + "(" + r6(t) + ")^2 = " + r2(h))
    else:
        print("Necesito 2 de los 3 datos (v0, h, R)")
        return
    vfy = G * t
    vf = sqrt(v0 * v0 + vfy * vfy)
    angc = degrees(atan2(vfy, v0))
    proc.append("vx (final horizontal velocity) = v0 = " + r2(v0) + " m/s (no cambia: ax = 0)")
    proc.append("vfy=g*t = " + GS + "(" + r6(t) + ") = " + r2(vfy))
    proc.append("vf (resultant velocity upon impact) = raiz(vx^2+vfy^2) = raiz(" + rp(v0) + "^2+" + r6(vfy) + "^2) = " + r2(vf) + " m/s")
    proc.append("ang (angle below the horizontal) = atan(vfy/vx) = " + r2(angc, 2) + " degrees")
    sep()
    proc_print(proc)
    sep()
    print("WHEN IT LEAVES THE EDGE (t = 0):")
    print("Initial horizontal velocity:")
    di("v0x = v0 =", r2(v0, 3), "m/s")
    print("Initial vertical velocity:")
    di("v0y = 0 m/s (sale horizontal)")
    print("Horizontal acceleration:")
    di("ax = 0 m/s2 (nada la empuja en x)")
    print("Vertical acceleration:")
    di("ay = -" + GS + " m/s2 (g, downward)")
    print("FALL:")
    print("Height:")
    di("h  =", r2(h, 3), "m")
    print("Time to reach the ground:")
    di("t  =", r2(t, 3), "s")
    print("How far from the base it hits the ground:")
    di("R  =", r2(R, 3), "m")
    print("AT IMPACT:")
    print("Final horizontal velocity:")
    di("vx =", r2(v0, 3), "m/s al llegar (no cambia)")
    print("Final vertical velocity:")
    print("vfy =", r2(vfy, 3), "m/s")
    di("  downward: vy = -" + r2(vfy, 3), "m/s")
    print("Resultant velocity upon impact:")
    print("vf =", r2(vf, 3), "m/s")
    di("  at", r2(angc, 2), "degrees below the horizontal")
    print("Acceleration (the whole time):")
    di("ax = 0, ay = -" + GS + " m/s2")
    proy_mas(v0, h, t)

def fraccion(msg):
    # 3/4, 1/2 o 0.75
    while True:
        s = pide(msg).replace(" ", "")
        if es_salir(s):
            raise AlMenu()
        try:
            if "/" in s:
                a, b = s.split("/", 1)
                v = nval(a) / nval(b)
            else:
                v = nval(s)
            if 0 <= v <= 1:
                return v
            print("va de 0 a 1 (1/2 = la mitad)")
        except (ValueError, ZeroDivisionError):
            print("no valido (vale: 3/4 o 0.75)")

def proy_mas(v0, h, tc):
    # el mismo tiro horizontal en un punto del camino
    R = v0 * tc
    while True:
        sep()
        print("MAS del mismo tiro (v0=" + r6(v0) + "):")
        print("1) x, y, v en un tiempo t")
        print("2) cuando ya BAJO d metros")
        print("3) cuando ya bajo una FRACCION")
        print("   de h (1/2, 3/4...)")
        print("4) cuando ya AVANZO x metros")
        print("0) listo")
        op = input("> ").strip()
        if op == "0":
            return
        if op not in ("1", "2", "3", "4"):
            print("opcion no valida (0 = listo)")
            continue
        sep()
        proc = []
        if op == "1":
            t = num("t time (s): ")
            if t < 0:
                print("t debe ser >= 0 (cuenta desde que sale)")
                continue
        elif op in ("2", "3"):
            if op == "2":
                d = num("d distance it has descended (m): ")
            else:
                fr = fraccion("fraction of the height (3/4 o 0.75): ")
                d = fr * h
                proc.append("d=fraccion*h = " + r6(fr) + "(" + r2(h) + ") = " + r2(d))
            if d < 0 or d > h * (1 + 1e-9):
                print("d va de 0 a h =", r2(h), "m")
                continue
            t = sqrt(2 * d / G)
            proc.append("t=raiz(2d/g) = raiz(2(" + r6(d) + ")/" + GS + ") = " + r2(t))
        else:
            if v0 == 0:
                print("v0 = 0: no avanza (cae vertical)")
                continue
            xa = num("x horizontal distance traveled (m): ")
            if xa < 0:
                print("x debe ser >= 0")
                continue
            t = xa / v0
            proc.append("t=x/v0 = " + r2(xa) + "/" + rp(v0) + " = " + r2(t))
        x = v0 * t
        dy = 0.5 * G * t * t
        vy = G * t
        v = sqrt(v0 * v0 + vy * vy)
        ang = degrees(atan2(vy, v0))
        if op != "4":
            proc.append("x (horizontal displacement) = v0*t = " + r2(v0) + "(" + r6(t) + ") = " + r2(x) + " m")
        if op in ("1", "4"):
            proc.append("bajo=.5gt^2 = " + GHS + "(" + r6(t) + ")^2 = " + r2(dy))
        proc.append("vx (horizontal velocity) = v0 = " + r2(v0) + " m/s (no cambia)")
        proc.append("vy=g*t = " + GS + "(" + r6(t) + ") = " + r2(vy))
        proc.append("v (resultant velocity) = raiz(vx^2+vy^2) = raiz(" + rp(v0) + "^2+" + r6(vy) + "^2) = " + r2(v) + " m/s")
        proc_print(proc)
        sep()
        if t > tc * (1 + 1e-9):
            print("OJO: ya toco el piso en t =", r2(tc), "s")
            di("  (estos numeros siguen la parabola)")
        print("Time:")
        di("t =", r2(t), "s (from the launch)")
        print("Horizontal displacement (X):")
        di("x =", r2(x), "m")
        print("Y position (from the launch point):")
        print("y =", "-" + r2(dy), "m")
        di("  height above the ground =", r2(h - dy), "m")
        print("Velocity components:")
        print("vx =", r2(v0), "m/s (no cambia)")
        di("vy =", "-" + r2(vy), "m/s (downward)")
        print("Acceleration:")
        di("ax = 0, ay = -" + GS + " m/s2 (no cambia)")
        print("Resultant velocity:")
        print("|v| =", r2(v), "m/s")
        di("  at", r2(ang, 2), "degrees below the horizontal")

# ---------- 7. PLANO HORIZONTAL ----------
def horizontal():
    print("1) caja jalada/empujada en piso")
    print("2) elevador (bascula): N = m(g +- a)")
    s = input("> ")
    if s == "2":
        tip("la bascula marca la NORMAL, no el peso")
        m = num("m mass (kg): ")
        a = num("a acceleration (m/s2, 0 si va constante): ")
        print("1) sube    2) baja")
        d = input("> ")
        if d == "2":
            N = m * (G - a)
            di("PROCEDIMIENTO:  N = m(g - a) = " + r2(m) + "(" + GS + "-" + rp(a) + ")")
        else:
            N = m * (G + a)
            di("PROCEDIMIENTO:  N = m(g + a) = " + r2(m) + "(" + GS + "+" + rp(a) + ")")
        di("real weight mg =", r2(m * G, 3), "N")
        di("N (what the scale reads) =", r2(N, 3), "N")
        if abs(a) < 0.0001:
            print("a=0: marca igual que en reposo (equilibrio)")
        elif N <= 0:
            print("N<=0: caida libre, sensacion de ingravidez")
        return
    piso_caja()

def pedir_masa():
    # la masa, o el peso en N (m = W/g)
    print("te dan: 1) la masa (kg)  2) el peso (N)")
    r = input("> ").strip()
    if r == "2":
        W = num("W weight (N): ")
        m = W / G
        print("  m = W/g = " + r6(W) + "/" + GS + " = " + r2(m) + " kg")
        return m
    return num("m mass (kg): ")

def dcl_piso(empuja, conF):
    print("FREE-BODY DIAGRAM:")
    print("            N")
    print("            ^")
    if not conF:
        print("  f <----- [m]")
    elif empuja:
        print("       F \\  |")
        print("          \\ |")
        print("  f <----- [m]")
    else:
        print("            |   / F")
        print("            |  /")
        print("  f <----- [m]")
    print("            |")
    print("            v")
    di("            W")

def piso_caja():
    tip("N NO es mg cuando F tiene angulo")
    print("Que te piden?")
    print("1) la aceleracion a")
    print("2) el coeficiente de friccion mu")
    print("3) la fuerza F que hace falta")
    print("4) el angulo de F (te dan F y f)")
    q = input("> ").strip()
    if q not in ("1", "2", "3", "4"):
        print("opcion no valida")
        return
    m = pedir_masa()
    W = m * G
    print("1) F jala (angulo ARRIBA de la horizontal)")
    print("2) F empuja (angulo ABAJO de la horizontal)")
    d = input("> ").strip()
    empuja = d == "2" or d == "e"
    sg = 1.0 if empuja else -1.0       # N = W + sg*Fy
    signo = "+" if empuja else "-"
    if q != "4":
        a_ = num("angle of F with the horizontal (degrees, 0 si horizontal): ")
    if q == "1":
        F = num("F applied force (N): ")
        mu = num("mu k kinetic friction coefficient: ")
    elif q == "2":
        F = num("F applied force (N): ")
        ac = num("a acceleration (m/s2, 0 si velocidad constante): ")
    elif q == "3":
        mu = num("mu k kinetic friction coefficient: ")
        ac = num("a acceleration (m/s2, 0 si velocidad constante): ")
    else:
        F = num("F applied force (N): ")
        f = num("f friction force (N): ")
        ac = num("a acceleration (m/s2, 0 si velocidad constante): ")
    dcl_piso(empuja, True)
    print("PROCEDIMIENTO:")
    di("  W (weight) = mg = " + r6(m) + "(" + GS + ") = " + r2(W) + " N")
    if q == "3":
        den = cos(radians(a_)) - sg * mu * sin(radians(a_))
        if den <= 0:
            print("con ese angulo y mu ninguna F lo mueve")
            return
        F = (m * ac + mu * W) / den
        print("  Sum Fy = 0:  N = W " + signo + " F*sin(" + r6(a_) + ")")
        print("  Sum Fx = ma:  F*cos(" + r6(a_) + ") - mu*N = ma")
        print("  F*cos(" + r6(a_) + ") - mu(W " + signo + " F*sin(" + r6(a_) + ")) = ma")
        di("  F (applied force) = (ma + mu*W)/(cos(" + r6(a_) + ") " + ("-" if empuja else "+") + " mu*sin(" + r6(a_) + ")) = (" + r6(m * ac) + "+" + r6(mu * W) + ")/" + r6(den) + " = " + r2(F) + " N")
    if q == "4":
        c = (m * ac + f) / F
        if c > 1:
            print("Imposible: F no alcanza para mover")
            print("la caja con esa friccion")
            return
        a_ = degrees(acos(c))
        print("  Sum Fx = ma:  F*cos(ang) - f = ma")
        di("  cos(ang) = (ma + f)/F = (" + r6(m * ac) + "+" + r6(f) + ")/" + r6(F) + " = " + r6(c))
        di("  ang (angle of F with the horizontal) = acos(" + r6(c) + ") = " + r2(a_, 2) + " degrees")
    Fx = F * cos(radians(a_))
    Fy = F * sin(radians(a_))
    N = W + sg * Fy
    di("  Fx (horizontal component of F) = F*cos(" + r6(a_) + ") = " + r6(F) + "cos(" + r6(a_) + ") = " + r2(Fx) + " N")
    di("  Fy (vertical component of F) = F*sin(" + r6(a_) + ") = " + r6(F) + "sin(" + r6(a_) + ") = " + r2(Fy) + " N")
    if empuja:
        print("  Sum Fy = 0:  N - W - Fy = 0")
        di("  N (normal force) = W + Fy = " + r6(W) + "+" + r6(Fy) + " = " + r2(N) + " N")
    else:
        print("  Sum Fy = 0:  N + Fy - W = 0")
        di("  N (normal force) = W - Fy = " + r6(W) + "-" + r6(Fy) + " = " + r2(N) + " N")
    if N <= 0:
        print("Ojo: N <= 0: F lo levanta del piso")
        return
    if q in ("1", "3"):
        f = mu * N
        di("  f (friction force) = mu*N = " + r6(mu) + "(" + r6(N) + ") = " + r2(f) + " N")
    if q == "1":
        ac = (Fx - f) / m
        print("  Sum Fx = ma:  Fx - f = ma")
        di("  a (acceleration) = (Fx-f)/m = (" + r6(Fx) + "-" + r6(f) + ")/" + r6(m) + " = " + r2(ac) + " m/s2")
    if q == "2":
        f = Fx - m * ac
        print("  Sum Fx = ma:  Fx - f = ma")
        di("  f (friction force) = Fx - ma = " + r6(Fx) + "-" + r6(m * ac) + " = " + r2(f) + " N")
        mu = f / N
        di("  mu (kinetic friction coefficient) = f/N = " + r6(f) + "/" + r6(N) + " = " + r2(mu, 4))
    if q == "4":
        mu = f / N
        di("  mu (kinetic friction coefficient) = f/N = " + r6(f) + "/" + r6(N) + " = " + r2(mu, 4))
    sep()
    print("Forces on the object:")
    print("W (weight) =", r2(W), "N, down")
    print("N (normal force) =", r2(N), "N, up")
    print("F (applied force) =", r2(F), "N,")
    print("  " + r2(a_, 2) + " degrees", "below" if empuja else "above", "the horizontal")
    di("f (friction) =", r2(f), "N, backward")
    if q == "4":
        print("Angle of F with the horizontal:")
        di("ang =", r2(a_, 2), "degrees")
    print("Normal force:")
    di("N =", r2(N, 3), "N")
    if q == "3":
        print("Force F needed:")
        di("F =", r2(F, 3), "N")
    if q in ("2", "4"):
        print("Kinetic friction coefficient:")
        di("mu =", r2(mu, 4))
    if q == "1":
        print("Friction force:")
        di("f =", r2(f, 3), "N")
        print("Acceleration:")
        di("a =", r2(ac, 3), "m/s2")
        if ac < 0:
            print("Ojo: Fx < f: revisa si siquiera arranca (estatica)")

# ---------- 15. EQUILIBRIO (Newton: suma de fuerzas = 0) ----------
def nf(x):
    return "%.5g" % x

def termino(c, nom, primero):
    # '0.5 A', ' - 0.866 B', 'B' (sin el 1)
    v = abs(c)
    t = nom if abs(v - 1) < 1e-12 else nf(v) + " " + nom
    if primero:
        return ("-" + t) if c < 0 else t
    return (" - " if c < 0 else " + ") + t

def lado(c1, n1, c2, n2):
    # lado izquierdo sin los terminos con coeficiente 0
    out = ""
    for c, n in ((c1, n1), (c2, n2)):
        if c != 0:
            out = out + termino(c, n, out == "")
    return out if out else "0"

def expr(k1, k2, nom):
    # 'k1 + k2 nom' sin el '0 +' cuando k1 = 0
    if k1 == 0:
        return termino(k2, nom, True)
    return nf(k1) + termino(k2, nom, False)

def sistema2(a11, a12, b1, a21, a22, b2, nA, nB, lA, lB, un):
    # a11 A + a12 B = b1 ; a21 A + a22 B = b2  por SUSTITUCION, paso a
    # paso como en el cuaderno. Devuelve (A, B) o None si no tiene solucion
    esc = max(abs(a11), abs(a12), abs(a21), abs(a22), abs(b1), abs(b2))
    def z(x):
        return 0.0 if abs(x) < 1e-12 * esc else x
    a11, a12, b1, a21, a22, b2 = z(a11), z(a12), z(b1), z(a21), z(a22), z(b2)
    print("  Sistema de ecuaciones:")
    di("  (1) " + lado(a11, nA, a12, nB) + " = " + nf(b1))
    di("  (2) " + lado(a21, nA, a22, nB) + " = " + nf(b2))
    # una ecuacion con una sola incognita: se despeja directo
    for (p1, p2, q, e, c1, c2, r, o) in (
            (a11, a12, b1, "(1)", a21, a22, b2, "(2)"),
            (a21, a22, b2, "(2)", a11, a12, b1, "(1)")):
        if p2 == 0 and p1 != 0 and c2 != 0:
            A = q / p1
            di("  De " + e + ": " + nA + " (" + lA + ") = " + nf(q) + "/" + nf(p1) + " = " + r2(A) + " " + un)
            B = (r - c1 * A) / c2
            di("  En " + o + ": " + nB + " (" + lB + ") = (" + nf(r) + termino(-c1, "(" + nf(A) + ")", False).replace(" (", "(") + ")/" + nf(c2) + " = " + r2(B) + " " + un)
            return A, B
        if p1 == 0 and p2 != 0 and c1 != 0:
            B = q / p2
            di("  De " + e + ": " + nB + " (" + lB + ") = " + nf(q) + "/" + nf(p2) + " = " + r2(B) + " " + un)
            A = (r - c2 * B) / c1
            di("  En " + o + ": " + nA + " (" + lA + ") = (" + nf(r) + termino(-c2, "(" + nf(B) + ")", False).replace(" (", "(") + ")/" + nf(c1) + " = " + r2(A) + " " + un)
            return A, B
    if a11 == 0:
        return None
    k1 = z(b1 / a11)
    k2 = -a12 / a11
    di("  De (1) despejo " + nA + ": " + nA + " = " + expr(k1, k2, nB))
    ca = a21 * k2 + a22
    cb = b2 - a21 * k1
    if abs(ca) < 1e-12 * max(1.0, esc):
        return None
    di("  En (2): " + nf(a21) + "(" + expr(k1, k2, nB) + ")" + termino(a22, nB, False) + " = " + nf(b2))
    di("  " + termino(ca, nB, True) + " = " + nf(cb))
    B = cb / ca
    A = k1 + k2 * B
    di("  " + nB + " (" + lB + ") = " + nf(cb) + "/" + nf(ca) + " = " + r2(B) + " " + un)
    di("  " + nA + " (" + lA + ") = " + expr(k1, k2, "(" + nf(B) + ")").replace(" (", "(") + " = " + r2(A) + " " + un)
    return A, B

def equilibrio():
    print("1) objeto colgado de 2 cuerdas")
    print("2) cuerda + fuerza horizontal")
    print("3) general: 2 fuerzas desconocidas")
    s = input("> ").strip()
    if s == "1":
        eq_dos_cuerdas()
    elif s == "2":
        eq_cuerda_horizontal()
    elif s == "3":
        eq_general()
    else:
        print("opcion no valida")

def ang_techo(nombre):
    # angulo de una cuerda con el techo (horizontal)
    a = num("angle of " + nombre + " (degrees): ")
    print("  medido desde: 1) el techo/horizontal")
    print("                2) la vertical/el poste")
    r = input("  > ").strip()
    if r == "2":
        a = 90 - a
        print("  con la horizontal:", r2(a, 2), "grados")
    return a

def pedir_peso():
    # el peso en N, o la masa (W = mg)
    print("te dan: 1) el peso (N)  2) la masa (kg)")
    r = input("> ").strip()
    if r == "2":
        m = num("m mass (kg): ")
        W = m * G
        print("  W = mg = " + r6(m) + "(" + GS + ") = " + r2(W) + " N")
        return W
    return num("W weight of the object (N): ")

def eq_dos_cuerdas():
    tip("cuerda A a la izquierda, B a la derecha")
    W = pedir_peso()
    a = ang_techo("rope A (left)")
    b = ang_techo("rope B (right)")
    den = sin(radians(a + b))
    if abs(den) < 1e-12:
        print("cuerdas horizontales: no pueden sostenerlo")
        return
    TA = W * cos(radians(b)) / den
    TB = W * cos(radians(a)) / den
    print("PROCEDIMIENTO:")
    di("  Sum Fx = 0: TB*cos(" + r6(b) + ") - TA*cos(" + r6(a) + ") = 0")
    di("  Sum Fy = 0: TA*sin(" + r6(a) + ") + TB*sin(" + r6(b) + ") - W = 0")
    sistema2(-cos(radians(a)), cos(radians(b)), 0.0,
             sin(radians(a)), sin(radians(b)), W,
             "TA", "TB", "tension in rope A", "tension in rope B", "N")
    sep()
    print("Tension in rope A:")
    di("TA =", r2(TA, 3), "N")
    print("Tension in rope B:")
    di("TB =", r2(TB, 3), "N")
    if abs(TA - TB) > 1e-9 * max(TA, TB):
        print("La mayor es", "A" if TA > TB else "B", "(la mas parada")
        print("carga mas peso)")

def eq_cuerda_horizontal():
    tip("la cuerda lo sostiene; F lo jala de lado (horizontal)")
    print("que dato te dan?")
    print("1) el peso o la masa  2) la fuerza F")
    k = input("> ").strip()
    if k == "2":
        F = num("F horizontal force (N): ")
    else:
        W = pedir_peso()
    print("angulo de la cuerda medido desde:")
    print("1) la vertical (el poste)  2) la horizontal")
    r = input("> ").strip()
    th = num("angle of the rope (degrees): ")
    if r == "2":
        th = 90 - th
        print("  desde la vertical:", r2(th, 2), "grados")
    if cos(radians(th)) <= 1e-12 or sin(radians(th)) <= 1e-12:
        print("con ese angulo no se puede (cuerda")
        print("horizontal o vertical)")
        return
    print("PROCEDIMIENTO:")
    if k == "2":
        T = F / sin(radians(th))
        W = T * cos(radians(th))
        di("  Sum Fx = 0: F - T*sin(" + r6(th) + ") = 0")
        di("  T (tension in the rope) = F/sin(" + r6(th) + ") = " + r6(F) + "/sin(" + r6(th) + ") = " + r2(T) + " N")
        di("  Sum Fy = 0: T*cos(" + r6(th) + ") - W = 0")
        di("  W (weight) = T*cos(" + r6(th) + ") = " + r6(T) + "cos(" + r6(th) + ") = " + r2(W) + " N")
        di("  m (mass) = W/g = " + r6(W) + "/" + GS + " = " + r2(W / G) + " kg")
    else:
        T = W / cos(radians(th))
        F = T * sin(radians(th))
        di("  Sum Fy = 0: T*cos(" + r6(th) + ") - W = 0")
        di("  T (tension in the rope) = W/cos(" + r6(th) + ") = " + r6(W) + "/cos(" + r6(th) + ") = " + r2(T) + " N")
        di("  Sum Fx = 0: F - T*sin(" + r6(th) + ") = 0")
        di("  F (horizontal force) = T*sin(" + r6(th) + ") = " + r6(T) + "sin(" + r6(th) + ") = " + r2(F) + " N")
    sep()
    print("Magnitude of the tension T in the rope:")
    di("T =", r2(T, 3), "N")
    print("Magnitude of F:")
    di("F =", r2(F, 3), "N")
    if k == "2":
        print("Weight and mass:")
        di("W =", r2(W, 3), "N,  m =", r2(W / G, 3), "kg")

def eq_general():
    tip("suma de fuerzas = 0; A y B = las que NO conoces")
    tip("direccion: arriba-izq, abajo... y su angulo")
    k = int(num("cuantas fuerzas CONOCIDAS (peso incluido)? "))
    Sx = 0.0
    Sy = 0.0
    for q in range(k):
        print("Fuerza conocida", q + 1, "(el peso: 8 abajo)")
        m = num("  magnitude (N): ")
        g = pedir_angulo("  angle (degrees): ")
        Sx = Sx + m * cos(radians(g))
        Sy = Sy + m * sin(radians(g))
    print("Direccion de la fuerza desconocida A:")
    da = pedir_angulo("  angle (degrees): ")
    print("Direccion de la fuerza desconocida B:")
    db = pedir_angulo("  angle (degrees): ")
    det = sin(radians(db - da))
    if abs(det) < 1e-9:
        print("A y B son paralelas: no se puede despejar")
        return
    A = (-Sx * sin(radians(db)) + Sy * cos(radians(db))) / det
    B = (-Sy * cos(radians(da)) + Sx * sin(radians(da))) / det
    print("PROCEDIMIENTO:")
    di("  Sum Fx (known) = " + r2(Sx) + " N, Sum Fy (known) = " + r2(Sy) + " N")
    di("  Sum Fx = 0: A*cos(" + r6(da) + ") + B*cos(" + r6(db) + ") + " + rp(Sx) + " = 0")
    di("  Sum Fy = 0: A*sin(" + r6(da) + ") + B*sin(" + r6(db) + ") + " + rp(Sy) + " = 0")
    sistema2(cos(radians(da)), cos(radians(db)), -Sx,
             sin(radians(da)), sin(radians(db)), -Sy,
             "A", "B", "force A", "force B", "N")
    sep()
    print("Magnitude of force A:")
    di("A =", r2(A, 3), "N")
    print("Magnitude of force B:")
    di("B =", r2(B, 3), "N")
    if A < 0 or B < 0:
        print("Ojo: negativo = esa fuerza apunta al")
        print("reves (una cuerda no puede empujar)")

# ---------- 8. PLANO INCLINADO ----------
def dcl_rampa(conF, sube):
    print("FREE-BODY DIAGRAM (x = along the ramp):")
    print("        N (perpendicular a la rampa)")
    print("        ^")
    if conF:
        print("  F --->|  (F jala " + ("hacia arriba" if sube else "hacia abajo") + ")")
    print("  f: contra el movimiento")
    print("       [m]")
    print("        |  Fwx = mg sin(ang): rampa abajo")
    di("        v  W = mg  (Fwy = mg cos(ang))")

def pasos_peso(m, W, th, Fwx, Fwy):
    print("PROCEDIMIENTO:")
    di("  W (weight) = mg = " + r6(m) + "(" + GS + ") = " + r2(W) + " N")
    di("  Fwx (weight along the ramp) = W*sin(" + r6(th) + ") = " + r6(W) + "sin(" + r6(th) + ") = " + r2(Fwx) + " N")
    di("  Fwy (weight into the ramp) = W*cos(" + r6(th) + ") = " + r6(W) + "cos(" + r6(th) + ") = " + r2(Fwy) + " N")

def inclinado():
    tip("x a lo largo de la rampa; + = hacia donde se mueve")
    th = num("ramp angle with the horizontal (degrees): ")
    m = pedir_masa()
    W = m * G
    Fwx = W * sin(radians(th))
    Fwy = W * cos(radians(th))
    print("Que pasa?")
    print("1) baja solo (sin fuerza aplicada)")
    print("2) lo jalan/empujan con una F")
    print("3) esta en reposo (quieto)")
    caso = input("> ").strip()
    if caso == "3":
        pasos_peso(m, W, th, Fwx, Fwy)
        print("  Sum Fy = 0:  N - Fwy = 0")
        di("  N (normal force) = Fwy = " + r2(Fwy) + " N")
        print("  Sum Fx = 0:  fs - Fwx = 0")
        di("  fs (static friction force) = Fwx = " + r2(Fwx) + " N")
        sep()
        print("Fwy component:")
        di("Fwy =", r2(Fwy, 3), "N")
        print("Normal force:")
        di("N =", r2(Fwy, 3), "N")
        print("Fwx component:")
        di("Fwx =", r2(Fwx, 3), "N")
        print("Static friction force:")
        di("fs =", r2(Fwx, 3), "N (holds it, up the ramp)")
        print("mu s minimo para que no resbale:")
        di("mu s = tan(ang) =", r2(tan(radians(th)), 4))
        return
    F = 0.0
    phi = 0.0
    sF = 1.0      # +1: F apunta rampa arriba
    sN = 1.0      # +1: F se separa de la rampa (alivia N)
    dirm = -1.0   # -1: baja, +1: sube
    q = "1"
    if caso == "2":
        print("F apunta: 1) rampa ARRIBA  2) rampa ABAJO")
        sF = -1.0 if input("> ").strip() == "2" else 1.0
        phi = num("angle of F with the ramp (degrees, 0 si paralela): ")
        if phi != 0:
            print("F: 1) se separa de la rampa (jala)")
            print("   2) aprieta contra la rampa (empuja)")
            sN = -1.0 if input("> ").strip() == "2" else 1.0
        print("el cuerpo: 1) sube  2) baja")
        dirm = -1.0 if input("> ").strip() == "2" else 1.0
        print("Que te piden?")
        print("1) la aceleracion (te dan F)")
        print("2) la F que hace falta (te dan a)")
        q = input("> ").strip()
        if q == "2":
            ac = num("a acceleration (m/s2, 0 si velocidad constante): ")
        else:
            F = num("F applied force (N): ")
    print("friccion: 1) me dan mu  2) me dan la fuerza f")
    print("          3) no hay friccion")
    fk = input("> ").strip()
    mu = 0.0
    fdada = None
    if fk == "1":
        mu = num("mu k kinetic friction coefficient: ")
    elif fk == "2":
        fdada = num("f friction force (N): ")
    sube = dirm > 0
    pasos_peso(m, W, th, Fwx, Fwy)
    if q == "2":
        # dir*(sF*F*cos(phi) - Fwx) - f = m*a, f = mu*(Fwy - sN*F*sin(phi))
        if fdada is None:
            den = sF * cos(radians(phi)) + dirm * mu * sN * sin(radians(phi))
            num_ = dirm * m * ac + Fwx + dirm * mu * Fwy
        else:
            den = sF * cos(radians(phi))
            num_ = dirm * m * ac + Fwx + dirm * fdada
        if abs(den) < 1e-12:
            print("con ese angulo F no sirve para moverlo")
            return
        F = num_ / den
    Fpar = F * cos(radians(phi))
    Fper = F * sin(radians(phi))
    if caso == "2":
        di("  Fpar (F along the ramp) = F*cos(" + r6(phi) + ") = " + r6(F) + "cos(" + r6(phi) + ") = " + r2(Fpar) + " N")
        if phi != 0:
            di("  Fper (F perpendicular) = F*sin(" + r6(phi) + ") = " + r6(F) + "sin(" + r6(phi) + ") = " + r2(Fper) + " N")
    N = Fwy - sN * Fper
    if caso == "2" and phi != 0:
        print("  Sum Fy = 0:  N " + ("+" if sN > 0 else "-") + " Fper - Fwy = 0")
        di("  N (normal force) = Fwy " + ("-" if sN > 0 else "+") + " Fper = " + r6(Fwy) + ("-" if sN > 0 else "+") + r6(Fper) + " = " + r2(N) + " N")
    else:
        print("  Sum Fy = 0:  N - Fwy = 0")
        di("  N (normal force) = Fwy = " + r2(N) + " N")
    if N < 0:
        print("Ojo: N < 0: F lo despega de la rampa")
        return
    if fdada is None:
        f = mu * N
        if fk == "1":
            di("  f (friction force) = mu*N = " + r6(mu) + "(" + r6(N) + ") = " + r2(f) + " N")
    else:
        f = fdada
    dcl_rampa(caso == "2", sube)
    eje = "rampa arriba" if sube else "rampa abajo"
    if caso == "2":
        if sube:
            ec = ("Fpar" if sF > 0 else "-Fpar") + " - Fwx"
        else:
            ec = "Fwx" + (" - Fpar" if sF > 0 else " + Fpar")
    else:
        ec = "Fwx"
    print("  Sum Fx = ma (x+ = " + eje + "):")
    di("    " + ec + " - f = ma")
    if q == "2":
        di("  F (applied force) = " + r2(F) + " N")
        a = ac
    else:
        a = (dirm * (sF * Fpar - Fwx) - f) / m
        if caso == "2":
            if sube:
                sus = ("" if sF > 0 else "-") + r6(Fpar) + "-" + r6(Fwx)
            else:
                sus = r6(Fwx) + ("-" if sF > 0 else "+") + r6(Fpar)
            di("  a (acceleration) = (" + ec + " - f)/m = (" + sus + "-" + r6(f) + ")/" + r6(m) + " = " + r2(a) + " m/s2")
        else:
            di("  a (acceleration) = (Fwx - f)/m = (" + r6(Fwx) + "-" + r6(f) + ")/" + r6(m) + " = " + r2(a) + " m/s2")
    sep()
    print("Normal force:")
    di("N =", r2(N, 3), "N")
    if fk != "3":
        print("Friction force:")
        di("f =", r2(f, 3), "N (contra el movimiento)")
    if q == "2":
        print("Force needed:")
        di("F =", r2(F, 3), "N")
        if F < 0:
            print("Ojo: F negativa = tendria que apuntar")
            print("al reves")
    print("Acceleration (" + ("up" if sube else "down") + " the ramp):")
    di("a =", r2(a, 3), "m/s2")
    if a < 0:
        if caso != "2":
            print("NO desliza: la friccion lo detiene")
            print("tan(ang) = " + r2(tan(radians(th)), 4) + " <= mu = " + r2(mu, 4) if fk == "1" else "(f >= Fwx)")
            return
        print("Ojo: a negativa: con esos datos no se")
        print("mueve hacia donde dijiste (frena o")
        print("ni arranca: revisa friccion estatica)")
        return
    rampa_mov(a, mu if fk == "1" else None)

def rampa_mov(a, mu):
    # velocidades y tiempos con la a de la rampa (MRUA)
    print("Velocidad/tiempo? (enter = no)")
    v0 = dato("v0 initial velocity (m/s, enter = 0): ")
    if v0 is None:
        v0 = 0.0
    L = dato("L length of the ramp (m, enter si no): ")
    t = dato("t time (s, enter si no): ")
    if L is None and t is None:
        return
    print("PROCEDIMIENTO:")
    if L is not None:
        vf = sqrt(v0 * v0 + 2 * a * L)
        di("  vf (final velocity) = raiz(v0^2+2aL) = raiz(" + rp(v0) + "^2+2(" + r6(a) + ")(" + r6(L) + ")) = " + r2(vf) + " m/s")
        if a > 0:
            tt = (vf - v0) / a
            di("  t (time) = (vf-v0)/a = (" + r6(vf) + "-" + rp(v0) + ")/" + r6(a) + " = " + r2(tt) + " s")
        sep()
        print("Final velocity at the bottom:")
        di("vf =", r2(vf, 3), "m/s")
        if a > 0:
            print("Time to reach the bottom:")
            di("t =", r2(tt, 3), "s")
        if mu is not None and mu > 0:
            d = vf * vf / (2 * mu * G)
            print("PROCEDIMIENTO (sigue en piso, mismo mu):")
            di("  a (acceleration) = -mu*g = -" + r6(mu) + "(" + GS + ") = " + r2(-mu * G) + " m/s2")
            di("  d (distance) = vf^2/(2*mu*g) = " + r6(vf) + "^2/(2(" + r6(mu) + ")(" + GS + ")) = " + r2(d) + " m")
            print("Distance on the floor before stopping:")
            di("d =", r2(d, 3), "m")
    if t is not None:
        vt = v0 + a * t
        xt = v0 * t + 0.5 * a * t * t
        print("PROCEDIMIENTO:")
        di("  v (velocity) = v0 + a*t = " + r6(v0) + "+" + r6(a) + "(" + r6(t) + ") = " + r2(vt) + " m/s")
        di("  x (distance) = v0*t + .5at^2 = " + r6(v0) + "(" + r6(t) + ")+.5(" + r6(a) + ")(" + r6(t) + ")^2 = " + r2(xt) + " m")
        sep()
        print("Final velocity after t =", r6(t), "s:")
        di("v =", r2(vt, 3), "m/s")
        print("Distance traveled:")
        di("x =", r2(xt, 3), "m")

# ---------- 9. POLEAS ----------
def poleas():
    tip("misma T y misma a; T queda ENTRE los dos pesos")
    print("1) Atwood  2) mesa+polea  3) rampa+polea")
    op = input("> ")
    if op == "1":
        m1 = num("m1 lighter mass (kg): "); m2 = num("m2 heavier mass (kg): ")
        a = (m2 - m1) * G / (m1 + m2)
        T = 2 * m1 * m2 * G / (m1 + m2)
    elif op == "2":
        m1 = num("m1 mass on the table (kg): "); m2 = num("m2 hanging mass (kg): ")
        mu = num("mu friction coefficient (0 si no hay): ")
        if m2 * G <= mu * m1 * G:
            di("No arranca (estatica). a=0, T =", r2(m2 * G, 2), "N (tension)")
            return
        a = (m2 - mu * m1) * G / (m1 + m2)
        T = m2 * (G - a)
    else:
        m1 = num("m1 mass on the ramp (kg): "); ang = num("angle (degrees): ")
        m2 = num("m2 hanging mass (kg): ")
        a = (m2 * G - m1 * G * sin(radians(ang))) / (m1 + m2)
        T = m2 * (G - a)
        if a < 0:
            print("Gana la rampa: m1 baja, m2 sube")
    print("PROCEDIMIENTO:")
    di("  a=(jala-retiene)/(m1+m2)")
    di("  T=m2(g-a) o T=m1(g+a) segun lado")
    di("a =", r2(abs(a), 3), "m/s2 (acceleration of the system)")
    di("T =", r2(T, 3), "N (rope tension)")

# ---------- 10. ENERGIA ----------
def energia():
    tip("sin tiempo en el problema -> energia es el camino")
    print("1) v = raiz(2gh)")
    print("2) rampa con friccion (f, largo)")
    print("3) energia perdida (Em0 vs Emf)")
    print("4) pista SIN friccion (A, B, C)")
    print("5) pista CON friccion f (A, B, C)")
    print("6) rampa + piso con mu: d al parar")
    print("7) K, U y Em de un punto")
    op = input("> ").strip()
    if op == "4" or op == "5":
        en_puntos(op == "5")
        return
    if op == "6":
        en_rampa_piso()
        return
    if op == "7":
        en_punto()
        return
    if op == "1":
        h = num("h height (m): ")
        print("PROCEDIMIENTO:  U=K -> mgh=.5mv^2")
        di("  v=raiz(2gh) = raiz(" + G2S + "(" + r2(h) + "))")
        di("v =", r2(sqrt(2 * G * h), 3), "m/s (velocity at the bottom)")
    elif op == "2":
        tip("friccion cobra el LARGO de rampa, no la altura")
        m = num("m mass (kg): "); h = num("h height (m): ")
        f = num("F friction force (N): "); d = num("ramp length (m): ")
        e = m * G * h - f * d
        if e < 0:
            print("La friccion gana: no llega abajo")
        else:
            di("v =", r2(sqrt(2 * e / m), 3), "m/s (velocity at the end of the ramp)")
    else:
        m = num("m mass (kg): "); h = num("h initial height (m): "); v = num("v final velocity (m/s): ")
        e0 = m * G * h
        ef = 0.5 * m * v * v
        print("PROCEDIMIENTO:")
        di("  Em0=mgh = (" + r2(m) + ")(" + GS + ")(" + r2(h) + ")")
        di("  Emf=.5mv^2 = .5(" + r2(m) + ")(" + r2(v) + ")^2")
        di("  Ff*d = Em0-Emf")
        di("Em0 =", r2(e0, 2), "J (initial mechanical energy)")
        di("Emf =", r2(ef, 2), "J (final mechanical energy)")
        di("lost Ff*d =", r2(e0 - ef, 2), "J (energy lost to friction)")

def en_puntos(con_f):
    # pista con puntos A, B, C...: Em se conserva, o cada tramo pierde
    # f*d por la friccion
    if con_f:
        tip("Em B = Em A - f*d  (d del tramo)")
    else:
        tip("sin friccion Em es igual en todos")
    m = num("m mass (kg): ")
    hA = num("hA height at point A (m): ")
    vA = dato("vA velocity at A (m/s, enter = 0 si la sueltan): ")
    if vA is None:
        vA = 0.0
    f = num("f friction force (N): ") if con_f else 0.0
    n = int(num("cuantos puntos despues de A? "))
    KA = 0.5 * m * vA * vA
    UA = m * G * hA
    E = KA + UA
    print("PROCEDIMIENTO:")
    di("  KA (kinetic energy at A) = .5mv^2 = .5(" + r6(m) + ")" + "(" + r6(vA) + ")^2 = " + r2(KA) + " J")
    di("  UA (potential energy at A) = mgh = " + r6(m) + "(" + GS + ")(" + r6(hA) + ") = " + r2(UA) + " J")
    di("  EmA (mechanical energy at A) = KA + UA = " + r6(KA) + "+" + r6(UA) + " = " + r2(E) + " J")
    prev = "A"
    for i in range(min(n, 8)):
        P = "BCDEFGHI"[i]
        if con_f:
            d = num("d distance " + prev + " to " + P + " (m): ")
            Wf = -f * d
            di("  Wf (work done by friction " + prev + " to " + P + ") = -f*d = -" + r6(f) + "(" + r6(d) + ") = " + r2(Wf) + " J")
            di("  Em" + P + " (mechanical energy at " + P + ") = Em" + prev + " + Wf = " + r6(E) + "+" + rp(Wf) + " = " + r2(E + Wf) + " J")
            E = E + Wf
        else:
            print("  Em" + P + " = EmA = " + r2(E) + " J (se conserva)")
        h = dato("h" + P + " height at " + P + " (m, enter si no la dan): ")
        v = None
        if h is None:
            v = dato("v" + P + " velocity at " + P + " (m/s, enter si no la dan): ")
        if h is None and v is None:
            sep()
            print("Mechanical energy at " + P + ":")
            di("Em" + P + " =", r2(E, 3), "J")
            if E >= 0:
                print("si se detiene en " + P + " (v = 0):")
                print("  h = Em/(mg) = " + r6(E) + "/(" + r6(m) + "(" + GS + "))")
                di("h" + P + " =", r2(E / (m * G), 3), "m (height)")
            prev = P
            continue
        if h is not None:
            U = m * G * h
            K = E - U
            di("  U" + P + " (potential energy at " + P + ") = mgh = " + r6(m) + "(" + GS + ")(" + r6(h) + ") = " + r2(U) + " J")
            if K < -1e-9:
                print("No llega a " + P + ": le falta")
                print("energia (Em " + r2(E) + " < U " + r2(U) + ")")
                return
            K = max(K, 0.0)
            v = sqrt(2 * K / m)
            di("  K" + P + " (kinetic energy at " + P + ") = Em - U = " + r6(E) + "-" + r6(U) + " = " + r2(K) + " J")
            di("  v" + P + " (velocity at " + P + ") = raiz(2K/m) = raiz(2(" + r6(K) + ")/" + r6(m) + ") = " + r2(v) + " m/s")
        else:
            K = 0.5 * m * v * v
            U = E - K
            h = U / (m * G)
            di("  K" + P + " (kinetic energy at " + P + ") = .5mv^2 = .5(" + r6(m) + ")(" + r6(v) + ")^2 = " + r2(K) + " J")
            di("  h" + P + " (height at " + P + ") = (Em - K)/(mg) = (" + r6(E) + "-" + r6(K) + ")/(" + r6(m) + "(" + GS + ")) = " + r2(h) + " m")
        sep()
        print("Velocity at point " + P + ":")
        di("v" + P + " =", r2(v, 3), "m/s")
        print("Height at point " + P + ":")
        di("h" + P + " =", r2(h, 3), "m")
        print("Kinetic / potential energy at " + P + ":")
        di("K" + P + " =", r2(K, 3), "J   U" + P + " =", r2(m * G * h, 3), "J")
        print("Mechanical energy at " + P + ":")
        di("Em" + P + " =", r2(E, 3), "J")
        prev = P

def en_rampa_piso():
    # baja la rampa con friccion y sigue en el piso hasta parar
    tip("rampa: Wf = mu*mg*cos(ang)*L, L = h/sin")
    m = num("m mass (kg): ")
    h = num("h height of the ramp (m): ")
    th = num("ramp angle with the horizontal (degrees): ")
    mu1 = num("mu on the ramp (0 si no hay): ")
    mu2 = dato("mu on the floor (enter = el mismo): ")
    if mu2 is None:
        mu2 = mu1
    v0 = dato("v0 initial velocity (m/s, enter = 0 si la sueltan): ")
    if v0 is None:
        v0 = 0.0
    s_ = sin(radians(th))
    if s_ <= 0:
        print("el angulo debe estar entre 0 y 90")
        return
    L = h / s_
    W = m * G
    N1 = W * cos(radians(th))
    f1 = mu1 * N1
    Wf1 = -f1 * L
    E0 = 0.5 * m * v0 * v0 + W * h
    K = E0 + Wf1
    print("PROCEDIMIENTO:")
    di("  L (length of the ramp) = h/sin(" + r6(th) + ") = " + r6(h) + "/sin(" + r6(th) + ") = " + r2(L) + " m")
    di("  N (normal force on the ramp) = mg*cos(" + r6(th) + ") = " + r6(W) + "cos(" + r6(th) + ") = " + r2(N1) + " N")
    di("  f (friction force on the ramp) = mu*N = " + r6(mu1) + "(" + r6(N1) + ") = " + r2(f1) + " N")
    di("  Wf (work done by friction on the ramp) = -f*L = -" + r6(f1) + "(" + r6(L) + ") = " + r2(Wf1) + " J")
    if v0 != 0:
        di("  Em0 (initial mechanical energy) = .5mv0^2 + mgh = " + r2(E0) + " J")
    else:
        di("  Em0 (initial mechanical energy) = mgh = " + r6(m) + "(" + GS + ")(" + r6(h) + ") = " + r2(E0) + " J")
    if v0 == 0 and mu1 >= tan(radians(th)):
        print("Ni arranca: mu >= tan(ang) = " + r2(tan(radians(th)), 4))
        return
    if K <= 0:
        print("La friccion lo para en la rampa:")
        print("no llega al piso")
        return
    vb = sqrt(2 * K / m)
    di("  K (kinetic energy at the bottom) = Em0 + Wf = " + r6(E0) + "+" + rp(Wf1) + " = " + r2(K) + " J")
    di("  v (velocity at the bottom) = raiz(2K/m) = raiz(2(" + r6(K) + ")/" + r6(m) + ") = " + r2(vb) + " m/s")
    sep()
    print("Velocity at the bottom of the ramp:")
    di("v =", r2(vb, 3), "m/s")
    print("Work done by friction on the ramp:")
    di("Wf =", r2(Wf1, 3), "J")
    if mu2 <= 0:
        print("Sin friccion en el piso no se para")
        return
    f2 = mu2 * W
    d = K / f2
    print("PROCEDIMIENTO (piso):")
    di("  N (normal force on the floor) = mg = " + r2(W) + " N")
    di("  f (friction force on the floor) = mu*N = " + r6(mu2) + "(" + r6(W) + ") = " + r2(f2) + " N")
    print("  K - f*d = 0  (se para: Kf = 0)")
    di("  d (distance on the floor) = K/f = " + r6(K) + "/" + r6(f2) + " = " + r2(d) + " m")
    if v0 == 0 and mu1 == mu2:
        print("  (atajo: d = h/mu - h/tan(ang))")
    sep()
    print("Distance on the horizontal surface")
    print("before stopping:")
    di("d =", r2(d, 3), "m")
    print("Work done by friction on the floor:")
    di("Wf =", r2(-K, 3), "J")

def en_punto():
    m = num("m mass (kg): ")
    v = num("v velocity (m/s): ")
    h = num("h height (m): ")
    K = 0.5 * m * v * v
    U = m * G * h
    print("PROCEDIMIENTO:")
    di("  K (kinetic energy) = .5mv^2 = .5(" + r6(m) + ")(" + r6(v) + ")^2 = " + r2(K) + " J")
    di("  U (potential energy) = mgh = " + r6(m) + "(" + GS + ")(" + r6(h) + ") = " + r2(U) + " J")
    di("  Em (mechanical energy) = K + U = " + r6(K) + "+" + r6(U) + " = " + r2(K + U) + " J")
    sep()
    print("Kinetic energy:")
    di("K =", r2(K, 3), "J")
    print("Potential energy:")
    di("U =", r2(U, 3), "J")
    print("Mechanical energy:")
    di("Em =", r2(K + U, 3), "J")

# ---------- 11. CONVERSIONES ----------
PRE = {"E": 1e18, "P": 1e15, "T": 1e12, "G": 1e9,
       "M": 1e6, "k": 1e3, "h": 1e2, "da": 1e1,
       "1": 1.0,
       "d": 1e-1, "c": 1e-2, "m": 1e-3, "u": 1e-6,
       "n": 1e-9, "p": 1e-12, "f": 1e-15, "a": 1e-18}

NOM = {"exa": "E", "peta": "P", "tera": "T", "giga": "G",
       "mega": "M", "kilo": "k", "hecto": "h", "deca": "da",
       "deci": "d", "centi": "c", "mili": "m", "micro": "u",
       "nano": "n", "pico": "p", "femto": "f", "atto": "a"}
UNI = ("mol", "cd", "Pa", "Hz", "m", "g", "s", "A", "L", "N", "J", "W")

ORDEN = ["E","P","T","G","M","k","h","da","1","d","c","m","u","n","p","f","a"]
PNOMD = {"E":"exa","P":"peta","T":"tera","G":"giga","M":"mega","k":"kilo",
         "h":"hecto","da":"deca","1":"","d":"deci","c":"centi","m":"mili",
         "u":"micro","n":"nano","p":"pico","f":"femto","a":"atto"}
UNOM = {"m":"metros","g":"gramos","s":"segundos","L":"litros","A":"amperes",
        "N":"newtons","J":"joules","W":"watts","Pa":"pascales",
        "mol":"moles","cd":"candelas"}

def nombre_completo(psym, uni):
    if uni in UNOM:
        base = UNOM[uni]
    elif uni:
        base = uni
    else:
        return ""
    return "(" + PNOMD.get(psym, "") + base + ")"

def tabla_completa(v, fac, uni):
    sep()
    print("valor en TODOS los prefijos:")
    for q in ORDEN:
        if q == "1":
            et = (uni if uni else "base") + " (sin prefijo)"
        else:
            et = q + uni
        print(" ", et, "=", "%g" % (v * fac / PRE[q]))

ULT_UNI = [""]
ULT_SYM = ["1"]

def menu_pref():
    print("1)E   2)P  3)T    4)G  5)M  6)k")
    print("7)h   8)da 9)BASE 10)d 11)c 12)m")
    print("13)u  14)n 15)p   16)f 17)a")

def parse_pref(p):
    if p.isdigit():
        i = int(p)
        if 1 <= i <= 17:
            ULT_SYM[0] = ORDEN[i - 1]
            return PRE[ORDEN[i - 1]]
        return None
    if p in UNI:
        ULT_UNI[0] = p
        ULT_SYM[0] = "1"
        return 1.0
    if p in PRE:
        ULT_SYM[0] = p
        return PRE[p]
    if p in NOM:
        ULT_SYM[0] = NOM[p]
        return PRE[NOM[p]]
    for u in UNI:
        if p.endswith(u):
            r = p[:-len(u)]
            if r in PRE:
                ULT_UNI[0] = u
                ULT_SYM[0] = r
                return PRE[r]
            if r in NOM:
                ULT_UNI[0] = u
                ULT_SYM[0] = NOM[r]
                return PRE[NOM[r]]
    return None

def etiqueta_pref(p, uni):
    if p.isdigit():
        q = ORDEN[int(p) - 1]
        return (uni if uni else "base") if q == "1" else q + uni
    return p

def pedir_prefijo(msg):
    menu_pref()
    print("(numero, o letras tipo km, pico)")
    while True:
        p = pide(msg)
        if p == "":
            return 1.0
        f = parse_pref(p)
        if f is not None:
            return f
        msg = "no valido, otra vez: "

def conversiones():
    print("1) prefijos (m, g, s, A, mol, cd...)")
    print("2) area (cm2<->m2 etc)")
    print("3) velocidad km/h <-> m/s")
    print("4) temperatura C <-> K")
    print("5) tiempo h/min <-> s")
    print("6) volumen m3 <-> L <-> mL")
    print("7) densidad g/cm3 <-> kg/m3")
    print("8) chuleta: unidades derivadas")
    print("9) operar en notacion cientifica")
    op = input("> ")
    if op == "1":
        tip("mueve el punto: k=10^3, c=10^-2, m=10^-3")
        v = num("valor (solo el numero): ")
        ULT_UNI[0] = ""
        a = pedir_prefijo("prefijo actual: ")
        uni = ULT_UNI[0]
        if uni == "":
            print("unidad: 1)m 2)g 3)s 4)L 5)N 6)J 7)W 8)Pa 9)mol 10)cd 0)ninguna")
            LU = ["m", "g", "s", "L", "N", "J", "W", "Pa", "mol", "cd"]
            u = input("> ")
            if u.isdigit() and 1 <= int(u) <= 10:
                uni = LU[int(u) - 1]
            elif u in UNOM:
                uni = u
        d = pide("destino (ENTER = tabla con TODOS): ")
        if d == "":
            tabla_completa(v, a, uni)
        else:
            b = parse_pref(d)
            if b is None:
                print("no entendi el destino; tabla completa:")
                tabla_completa(v, a, uni)
            else:
                ps = ULT_SYM[0]
                sim = (uni if uni else "base") if ps == "1" else ps + uni
                print("=", "%g" % (v * a / b), sim, nombre_completo(ps, uni))
    elif op == "2":
        tip("el prefijo se ELEVA: 1 cm2 = 10^-4 m2")
        v = num("valor (solo el numero): ")
        a = pedir_prefijo("prefijo actual: ")
        b = pedir_prefijo("prefijo destino: ")
        print("=", "%g" % (v * (a / b) ** 2))
    elif op == "3":
        tip("1 m/s = 3.6 km/h")
        v = num("valor (solo el numero): ")
        print("1) km/h -> m/s    2) m/s -> km/h")
        d = input("> ")
        if d == "1":
            di("=", r2(v / 3.6, 4), "m/s")
        else:
            di("=", r2(v * 3.6, 4), "km/h")
    elif op == "4":
        tip("K = C + 273.15; el Kelvin no usa grados")
        v = num("valor (solo el numero): ")
        print("1) C -> K    2) K -> C")
        d = input("> ")
        if d == "1":
            di("=", r2(v + 273.15, 2), "K")
        else:
            di("=", r2(v - 273.15, 2), "C")
    elif op == "5":
        v = num("valor (solo el numero): ")
        print("1) horas -> s   2) min -> s   3) s -> min y h")
        d = input("> ")
        if d == "1":
            di("=", "%.10g" % (v * 3600), "s")
        elif d == "2":
            di("=", "%.10g" % (v * 60), "s")
        else:
            di("=", "%.10g" % (v / 60), "min =", "%.10g" % (v / 3600), "h")
    elif op == "6":
        tip("1 m3 = 1000 L; 1 L = 1000 mL; 1 mL = 1 cm3")
        v = num("valor (solo el numero): ")
        print("1) m3 -> L y mL   2) L -> m3 y mL   3) mL -> L y m3")
        d = input("> ")
        if d == "1":
            di("=", "%.10g" % (v * 1000), "L =", "%.10g" % (v * 1e6), "mL")
        elif d == "2":
            di("=", "%g" % (v / 1000), "m3 =", "%g" % (v * 1000), "mL")
        else:
            di("=", "%g" % (v / 1000), "L =", "%g" % (v / 1e6), "m3")
    elif op == "7":
        tip("g/cm3 -> kg/m3: multiplica x1000 (agua = 1000)")
        v = num("valor (solo el numero): ")
        print("1) g/cm3 -> kg/m3    2) kg/m3 -> g/cm3")
        d = input("> ")
        if d == "1":
            di("=", "%.10g" % (v * 1000), "kg/m3")
        else:
            di("=", "%g" % (v / 1000), "g/cm3")
    elif op == "9":
        tip("escribe 4e-3 o 4x10^-3; da mantisa entre 1 y 10")
        a = num("primer numero: ")
        o = input("operacion (* / + -): ")
        b = num("segundo numero: ")
        if o == "*":
            r = a * b
        elif o == "/":
            if b == 0:
                print("no se divide entre cero")
                return
            r = a / b
        elif o == "+":
            r = a + b
        else:
            r = a - b
        print("=", "%g" % r)
        di("= ", "%e" % r, "(forma larga)")
    elif op == "8":
        print("N  = kg*m/s2   (fuerza)")
        print("Pa = N/m2      (presion)")
        print("J  = N*m       (trabajo/energia)")
        print("W  = J/s       (potencia)")
        print("L  = 0.001 m3  (volumen)")
        print("rho= kg/m3     (densidad)")
        tip("todo lo no fundamental es derivado")

# ---------- 12. GRAFICAS POR TRAMOS ----------
def graficas():
    tip("x-t: pendiente = v | v-t: pendiente = a, AREA = x")
    m = input("tipo (1=x-t, 2=v-t): ")
    n = int(num("cuantos puntos (esquinas)? "))
    ts = []
    ys = []
    if m == "1":
        et = "x"
        un = " position (m): "
    else:
        et = "v"
        un = " velocity (m/s): "
    for i in range(n):
        ts.append(num("t" + str(i + 1) + " time (s): "))
        ys.append(num(et + str(i + 1) + un))
    sep()
    dist = 0.0
    despl = 0.0
    for i in range(n - 1):
        dt = ts[i + 1] - ts[i]
        dy = ys[i + 1] - ys[i]
        if dt <= 0:
            print("tramo", i + 1, ": tiempos no crecen, lo salto")
            continue
        print("tramo", r6(ts[i]), "-", r6(ts[i + 1]), "s:")
        if m == "1":
            v = dy / dt
            if v == 0:
                print("  REPOSO (linea plana)")
            elif v > 0:
                di("  MRU direccion + : v =", r2(v, 3), "m/s (velocity)")
            else:
                di("  MRU direccion - : v =", r2(v, 3), "m/s (velocity)")
            di("  v=dx/dt = (" + r2(ys[i+1]) + "-" + rp(ys[i]) + ")/" + rp(dt))
            dist = dist + abs(dy)
        else:
            a = dy / dt
            v1 = ys[i]
            v2 = ys[i + 1]
            if v1 == 0 and v2 == 0:
                print("  REPOSO")
            elif a == 0:
                di("  v constante (MRU): v =", r2(v1, 3), "m/s (velocity)")
            elif v1 * a >= 0 and v2 * a >= 0:
                di("  ACELERA: a =", r2(a, 3), "m/s2 (acceleration)")
            else:
                di("  FRENA: a =", r2(a, 3), "m/s2 (acceleration)")
            if v1 * v2 < 0:
                tc = -v1 / a
                a1 = 0.5 * v1 * tc
                a2 = 0.5 * v2 * (dt - tc)
                area = a1 + a2
                dist = dist + abs(a1) + abs(a2)
                print("  (cruza v=0: cambia de sentido)")
            else:
                area = (v1 + v2) / 2 * dt
                dist = dist + abs(area)
            di("  area=(v1+v2)/2*dt =", r2(area, 3), "m (displacement)")
            despl = despl + area
    sep()
    if m == "1":
        despl = ys[-1] - ys[0]
    T = ts[-1] - ts[0]
    di("total distance =", r2(dist, 3), "m (total distance traveled)")
    di("displacement =", r2(despl, 3), "m (final - initial)")
    if T > 0:
        di("average velocity =", r2(despl / T, 3), "m/s (desplaz/t)")
        di("average speed =", r2(dist / T, 3), "m/s (dist/t)")

# ---------- 13. TRABAJO Y POTENCIA ----------
def trabajo():
    tip("W = F*d*cos(ang) | solo la componente EN la direccion cuenta")
    print("1) W de una fuerza (F, d, angulo)")
    print("2) W neto por teorema (Kf - Ki)")
    print("3) W contra la gravedad (subir masa)")
    print("4) potencia (W y t, o F y v)")
    print("5) caja en el PISO: W de c/fuerza")
    print("6) caja en RAMPA: W de c/fuerza")
    op = input("> ").strip()
    if op == "5":
        trabajo_piso()
        return
    if op == "6":
        trabajo_rampa()
        return
    if op == "1":
        F = num("F force (N): ")
        d = num("d distance (m): ")
        ang = num("angle between F and d (degrees, 0 si van juntas): ")
        W = F * d * cos(radians(ang))
        print("PROCEDIMIENTO:")
        di("  W=F*d*cos(ang) = " + r2(F) + "(" + r2(d) + ")cos(" + r2(ang) + ")")
        di("W =", r2(W, 3), "J (work)")
        if abs(ang - 90) < 0.001:
            print("ang=90: la fuerza NO hace trabajo (ni N ni peso horizontal)")
        elif W < 0:
            print("W negativo: la fuerza quita energia (friccion, frenar)")
    elif op == "2":
        tip("W neto = cambio de energia cinetica")
        m = num("m mass (kg): ")
        v0 = num("v initial velocity (m/s): ")
        vf = num("v final velocity (m/s): ")
        Ki = 0.5 * m * v0 * v0
        Kf = 0.5 * m * vf * vf
        print("PROCEDIMIENTO:")
        di("  Ki=.5mv0^2 = " + r2(Ki) + "  Kf=.5mvf^2 = " + r2(Kf))
        di("  W neto = Kf - Ki")
        di("Ki =", r2(Ki, 3), "J (initial kinetic energy)")
        di("Kf =", r2(Kf, 3), "J (final kinetic energy)")
        di("W neto =", r2(Kf - Ki, 3), "J (net work)")
    elif op == "3":
        m = num("m mass (kg): ")
        h = num("h height (m): ")
        print("PROCEDIMIENTO:  W = mgh (contra la gravedad)")
        di("  W = " + r2(m) + "(" + GS + ")(" + r2(h) + ")")
        di("W =", r2(m * G * h, 3), "J (= potential energy gained)")
        tip("la gravedad hace -mgh; el camino no importa, solo h")
    elif op == "4":
        print("  1) con trabajo y tiempo   2) con fuerza y velocidad")
        s = input("  > ")
        if s == "2":
            F = num("F force (N): ")
            v = num("v velocity (m/s): ")
            di("PROCEDIMIENTO:  P = F*v")
            di("P =", r2(F * v, 3), "W (power)")
        else:
            W = num("W work (J): ")
            t = num("t time (s): ")
            if t == 0:
                print("t no puede ser 0")
                return
            P = W / t
            di("PROCEDIMIENTO:  P = W/t = " + r2(W) + "/" + rp(t))
            print("P =", r2(P, 3), "W (power)")
            di("  =", r2(P / 745.7, 4), "hp")

def pedir_mu_f():
    # (mu, None) si dan mu; (None, f) si dan la fuerza de friccion
    print("friccion: 1) me dan mu  2) me dan f")
    print("          3) no hay friccion")
    fk = input("> ").strip()
    if fk == "2":
        return None, num("f friction force (N): ")
    if fk == "3":
        return 0.0, None
    return num("mu k kinetic friction coefficient: "), None

def w_vf(m, Wn):
    # teorema trabajo-energia: Wnet = Kf - Ki
    v0 = dato("v0 initial velocity (m/s, enter si no piden vf): ")
    if v0 is None:
        return
    v2 = v0 * v0 + 2 * Wn / m
    print("PROCEDIMIENTO:  Wnet = .5mvf^2 - .5mv0^2")
    if v2 < 0:
        print("vf^2 < 0: se frena antes de esa d")
        return
    vf = sqrt(v2)
    di("  vf (final velocity) = raiz(v0^2 + 2Wnet/m) = raiz(" + rp(v0) + "^2+2(" + r6(Wn) + ")/" + r6(m) + ") = " + r2(vf) + " m/s")
    print("Final velocity (work-energy):")
    di("vf =", r2(vf, 3), "m/s")

def trabajo_piso():
    tip("W de N y del peso = 0 (van a 90)")
    m = pedir_masa()
    W = m * G
    print("1) F jala (angulo ARRIBA de la horizontal)")
    print("2) F empuja (angulo ABAJO de la horizontal)")
    empuja = input("> ").strip() == "2"
    F = num("F applied force (N): ")
    a_ = num("angle of F with the horizontal (degrees, 0 si horizontal): ")
    mu, fdada = pedir_mu_f()
    d = num("d distance (m): ")
    Fx = F * cos(radians(a_))
    Fy = F * sin(radians(a_))
    N = W + Fy if empuja else W - Fy
    dcl_piso(empuja, True)
    print("PROCEDIMIENTO:")
    di("  W (weight) = mg = " + r6(m) + "(" + GS + ") = " + r2(W) + " N")
    if a_ != 0:
        di("  Fx (horizontal part of F) = F*cos(" + r6(a_) + ") = " + r6(F) + "cos(" + r6(a_) + ") = " + r2(Fx) + " N")
        di("  Fy (vertical part of F) = F*sin(" + r6(a_) + ") = " + r6(F) + "sin(" + r6(a_) + ") = " + r2(Fy) + " N")
        print("  Sum Fy = 0:  N " + ("- Fy" if empuja else "+ Fy") + " - W = 0")
        di("  N (normal force) = W " + ("+" if empuja else "-") + " Fy = " + r6(W) + ("+" if empuja else "-") + r6(Fy) + " = " + r2(N) + " N")
    else:
        di("  N (normal force) = W = " + r2(N) + " N")
    if N < 0:
        print("Ojo: N < 0: F levanta la caja")
        return
    if fdada is None:
        f = mu * N
        if mu:
            di("  f (friction force) = mu*N = " + r6(mu) + "(" + r6(N) + ") = " + r2(f) + " N")
    else:
        f = fdada
    WF = Fx * d
    Wf = -f * d
    Wn = WF + Wf
    di("  WF (work done by the applied force) = F*d*cos(" + r6(a_) + ") = " + r6(F) + "(" + r6(d) + ")cos(" + r6(a_) + ") = " + r2(WF) + " J")
    if f:
        di("  Wf (work done by friction) = f*d*cos(180) = -f*d = -" + r6(f) + "(" + r6(d) + ") = " + r2(Wf) + " J")
    print("  W de N y del peso = 0 (cos 90 = 0)")
    di("  Wnet (net work) = WF + Wf = " + r6(WF) + "+" + rp(Wf) + " = " + r2(Wn) + " J")
    sep()
    print("Work done by the applied force:")
    di("WF =", r2(WF, 3), "J")
    print("Work done by the friction force:")
    di("Wf =", r2(Wf, 3), "J")
    print("Work done by the weight and N:")
    di("0 J (perpendicular al movimiento)")
    print("Net work done on the box:")
    di("Wnet =", r2(Wn, 3), "J")
    print("At constant velocity (Kf = Ki):")
    di("Wnet = 0 J  (WF = -Wf)")
    if fdada is None and mu > 0:
        den = cos(radians(a_)) + (-mu if empuja else mu) * sin(radians(a_))
        if den > 0:
            Fc = mu * W / den
            print("PROCEDIMIENTO (velocidad constante):")
            print("  Sum Fx = 0: F*cos(ang) = mu*N")
            di("  F (force for constant velocity) = mu*W/(cos(" + r6(a_) + ")" + ("-" if empuja else "+") + "mu*sin(" + r6(a_) + ")) = " + r6(mu * W) + "/" + r6(den) + " = " + r2(Fc) + " N")
            WFc = Fc * cos(radians(a_)) * d
            di("  WF (work done by F) = F*cos(" + r6(a_) + ")*d = " + r2(WFc) + " J")
            di("  Wf (work done by friction) = -WF = " + r2(-WFc) + " J")
    w_vf(m, Wn)

def trabajo_rampa():
    tip("Wg = -mgh subiendo; N no hace W")
    th = num("ramp angle with the horizontal (degrees): ")
    m = pedir_masa()
    W = m * G
    print("el cuerpo: 1) sube  2) baja")
    sube = input("> ").strip() != "2"
    print("hay fuerza aplicada F? 1) si  2) no")
    conF = input("> ").strip() != "2"
    F = 0.0
    phi = 0.0
    sF = 1.0      # +1: F apunta rampa arriba
    sN = 1.0      # +1: F se separa de la rampa (alivia N)
    if conF:
        F = num("F applied force (N): ")
        print("F apunta: 1) rampa ARRIBA  2) rampa ABAJO")
        sF = -1.0 if input("> ").strip() == "2" else 1.0
        phi = num("angle of F with the ramp (degrees, 0 si paralela): ")
        if phi != 0:
            print("F: 1) se separa de la rampa (jala)")
            print("   2) aprieta contra la rampa (empuja)")
            sN = -1.0 if input("> ").strip() == "2" else 1.0
    mu, fdada = pedir_mu_f()
    print("te dan: 1) d, lo que recorre en la rampa")
    print("        2) h, la altura (d = h/sin)")
    if input("> ").strip() == "2":
        h = num("h height (m): ")
        d = h / sin(radians(th))
        dada_h = True
    else:
        d = num("d distance along the ramp (m): ")
        h = d * sin(radians(th))
        dada_h = False
    dirm = 1.0 if sube else -1.0
    Fwy = W * cos(radians(th))
    Fpar = F * cos(radians(phi))
    Fper = F * sin(radians(phi))
    N = Fwy - sN * Fper
    print("PROCEDIMIENTO:")
    di("  W (weight) = mg = " + r6(m) + "(" + GS + ") = " + r2(W) + " N")
    if dada_h:
        di("  d (distance along the ramp) = h/sin(" + r6(th) + ") = " + r6(h) + "/sin(" + r6(th) + ") = " + r2(d) + " m")
    else:
        di("  h (height) = d*sin(" + r6(th) + ") = " + r6(d) + "sin(" + r6(th) + ") = " + r2(h) + " m")
    di("  Fwy (weight into the ramp) = W*cos(" + r6(th) + ") = " + r6(W) + "cos(" + r6(th) + ") = " + r2(Fwy) + " N")
    if conF and phi != 0:
        di("  Fpar (F along the ramp) = F*cos(" + r6(phi) + ") = " + r6(F) + "cos(" + r6(phi) + ") = " + r2(Fpar) + " N")
        di("  Fper (F perpendicular) = F*sin(" + r6(phi) + ") = " + r6(F) + "sin(" + r6(phi) + ") = " + r2(Fper) + " N")
        print("  Sum Fy = 0:  N " + ("+" if sN > 0 else "-") + " Fper - Fwy = 0")
        di("  N (normal force) = Fwy " + ("-" if sN > 0 else "+") + " Fper = " + r6(Fwy) + ("-" if sN > 0 else "+") + r6(Fper) + " = " + r2(N) + " N")
    else:
        di("  N (normal force) = Fwy = " + r2(N) + " N")
    if N < 0:
        print("Ojo: N < 0: F lo despega de la rampa")
        return
    if fdada is None:
        f = mu * N
        if mu:
            di("  f (friction force) = mu*N = " + r6(mu) + "(" + r6(N) + ") = " + r2(f) + " N")
    else:
        f = fdada
    WF = sF * dirm * Fpar * d
    Wf = -f * d
    Wg = -dirm * W * h
    Wn = WF + Wf + Wg
    if conF:
        sg = "" if sF * dirm > 0 else "-"
        di("  WF (work done by the applied force) = " + sg + "F*cos(" + r6(phi) + ")*d = " + sg + r6(Fpar) + "(" + r6(d) + ") = " + r2(WF) + " J")
    if f:
        di("  Wf (work done by friction) = -f*d = -" + r6(f) + "(" + r6(d) + ") = " + r2(Wf) + " J")
    di("  Wg (work done by gravity) = " + ("-" if sube else "") + "mgh = " + ("-" if sube else "") + r6(W) + "(" + r6(h) + ") = " + r2(Wg) + " J")
    print("  W de N = 0 (cos 90 = 0)")
    di("  Wnet (net work) = WF + Wf + Wg = " + r6(WF) + "+" + rp(Wf) + "+" + rp(Wg) + " = " + r2(Wn) + " J")
    sep()
    if conF:
        print("Work done by the applied force:")
        di("WF =", r2(WF, 3), "J")
    print("Work done by the friction force:")
    di("Wf =", r2(Wf, 3), "J")
    print("Work done by gravity (weight):")
    di("Wg =", r2(Wg, 3), "J")
    print("Work done by the normal force:")
    di("WN = 0 J")
    print("Net work:")
    di("Wnet =", r2(Wn, 3), "J")
    w_vf(m, Wn)

# ---------- MENU PRINCIPAL ----------
ops = [("Unidades", conversiones),
       ("Vectores", vectores),
       ("Graficas", graficas),
       ("MRU", mru),
       ("MRUA", mrua),
       ("Derrape", derrape),
       ("Caida libre", caida),
       ("Lanz vert", vertical),
       ("Proyectil", proyectil),
       ("Fuerzas piso", horizontal),
       ("Inclinado", inclinado),
       ("Poleas", poleas),
       ("Energia", energia),
       ("Trabajo/Potencia", trabajo),
       ("Equilibrio", equilibrio),
       ("g", cambia_g)]

def nom_op(i):
    # la opcion de g muestra el valor que se esta usando
    return "g=" + GS if ops[i][0] == "g" else ops[i][0]

def fisica():
    print(">>> FISICA v10  (g = " + GS + ")")
    while True:
        sep()
        print("FISICA - menu principal")
        mit = (len(ops) + 1) // 2
        for i in range(mit):
            izq = str(i + 1) + ")" + nom_op(i)
            j = i + mit
            if j < len(ops):
                der = str(j + 1) + ")" + nom_op(j)
            else:
                der = ""
            print(izq + " " * (16 - len(izq)) + der)
        print("0)SALIR")
        op = input("> ").strip()
        if op == "0" or op == "q":
            print("Saliste de FISICA. Exito en el examen!")
            break
        try:
            k = int(op) - 1
        except ValueError:
            k = -1
        if not 0 <= k < len(ops):
            print("Opcion no valida")
            continue
        sep()
        try:
            ops[k][1]()
        except AlMenu:
            print("(regresaste al menu)")
        except Exception as err:
            print("Error con esos datos:", err)
            print("(revisa ceros, negativos o datos que faltan)")
        input("(enter para volver al menu)")


# correr el programa otra vez vuelve a abrir el menu
try:
    fisica()
finally:
    sys.modules.pop(__name__, None)
