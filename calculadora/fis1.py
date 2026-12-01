# fis1 - Fisica 1: caida, proyectil, fuerzas, rampa, equilibrio
# Para la TI-Nspire CX II CAS de Adrian (MicroPython 1.11).
# GENERADO por build.py desde src/fisica.py:
# no lo edites a mano; edita src/ y corre  python3 build.py

from math import *
import sys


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
    if r == "1" or r == "9.81":
        pone_g(9.81)
    elif r == "2" or r == "9.8":
        pone_g(9.8)
    elif r == "3":
        g = num("g (m/s2): ")
        if not 1 <= g <= 30:
            print("g va positiva, entre 1 y 30")
            print("(el signo lo pone el programa)")
            return
        pone_g(g)
    else:
        print("no cambie nada: escribe 1, 2 o 3")
        return
    print("listo: g = " + GS + " m/s2 en ESTE")
    print("programa (cada uno tiene su g)")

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

def coma1(t):
    # un solo numero: '1,200' y '89,000,000' = miles (asi escribe la
    # maestra); '20,5' y '0,005' = decimal; '1,234.5': la coma es de miles
    if "," not in t:
        return t
    if "." in t:
        return t.replace(",", "")
    p = t.split(",")
    if p[0].isdigit() and p[0][0] != "0" and len(p[0]) <= 3:
        miles = True
        for q in p[1:]:
            if len(q) != 3 or not q.isdigit():
                miles = False
        if miles:
            return t.replace(",", "")
    return t.replace(",", ".")

def comas(s):
    # cada numero de una cuenta por separado: 1,200/100 = 12
    if "," not in s:
        return s
    out = ""
    t = ""
    for ch in s:
        if ch in "0123456789.,":
            t = t + ch
        else:
            out = out + coma1(t) + ch
            t = ""
    return out + coma1(t)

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
    if len(msg) > 12:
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
                antes, r = s.rsplit(c, 1)
                letra = False
                cifra = False
                for ch in antes:
                    letra = letra or ch.isalpha()
                    cifra = cifra or ch.isdigit()
                if letra or not cifra:
                    return nval(r)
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

def pos(msg):
    # un dato que debe ser > 0 (masa, peso): si no, lo vuelve a pedir
    while True:
        v = num(msg)
        if v > 0:
            return v
        print("debe ser mayor que 0 (q = menu)")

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

def elige(n, d=None, cero=False):
    # opcion de un submenu: 1..n (y 0 si cero). Enter vuelve a preguntar,
    # salvo donde el menu dice '(enter)' (ahi se pasa d=""); q = menu;
    # cualquier otra cosa (0.10, km, abc) NO se toma como opcion
    while True:
        r = input("> ").strip()
        if es_salir(r):
            raise AlMenu()
        if r == "" and d is not None:
            return d
        if r.isdigit() and (1 <= int(r) <= n or (cero and r == "0")):
            return r
        print("opcion no valida: escribe " + ("0 a " if cero else "1 a ") + str(n))
        print("(q = regresar al menu)")

def sep():
    print("-" * 26)

def tip(t):
    print("* TIP:", t)

def r2(x, n=3):
    # n decimales sin colas tipo 78.43000000000001 de MicroPython; el
    # empujoncito redondea .xxx5 hacia arriba, como la calculadora
    if x == x and 1e-6 < abs(x) < 0.01 and n >= 3:
        t = "%.3g" % x
        if "e" in t:
            m, e = t.split("e")
            t = m + "x10^" + str(int(e))
        return t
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

def un_lee(msg):
    # texto corto (unidad, rumbo, opcion); quita el pedazo de pregunta
    # que la calc a veces regresa pegado; q = menu
    s = pide(msg).rsplit(":", 1)[-1].rsplit(">", 1)[-1].strip()
    if es_salir(s):
        raise AlMenu()
    return s

def un_op(n):
    # opcion 1..n de un submenu; si no vale, la vuelve a pedir
    while True:
        d = un_lee("> ")
        if d.isdigit() and 1 <= int(d) <= n:
            return d
        print("escribe 1 a " + str(n) + " (q = menu)")


def ang_rumbo(s):
    # angulo estandar (desde +x, antihorario) o None; acepta NE, N30E,
    # E30N, 30 N of E y en ingles: North, Northwest, South...
    s = s.upper()
    for a, b in ((" ", ""), ("DEG", ""), ("NORTH", "N"), ("SOUTH", "S"),
                 ("EAST", "E"), ("WEST", "W")):
        s = s.replace(a, b)
    if s in CARD:
        return CARD[s]
    # 30NOFE: desde E, 30 hacia N  |  N30E: desde N, 30 hacia E
    k = s.find("OF")
    g, b, c = (s[:k - 1], s[k - 1], s[k + 2:]) if k > 0 else (s[1:-1], s[-1:], s[:1])
    b = b.replace("O", "W")
    c = c.replace("O", "W")
    if len(b) != 1 or len(c) != 1 or b not in "NSEW" or c not in "NSEW":
        return None
    try:
        g = float(g)
    except ValueError:
        return None
    d = (CARD[b] - CARD[c]) % 360
    if d == 90 or d == 270:
        return (CARD[c] + (g if d == 90 else -g)) % 360
    return None

def pedir_angulo(msg):
    # direccion en palabras -> angulo estandar (desde +x, contra reloj)
    print("  hacia donde apunta?\n  1)arriba-der    2)arriba-izq\n"
          "  3)abajo-izq     4)abajo-der\n  5)derecha       6)izquierda\n"
          "  7)arriba        8)abajo\n  9)rumbo N30E    0)ya es estandar\n"
          "  (o escribe North, NW, 30 N of E)")
    while True:
        d = un_lee("  > ")
        if len(d) == 1 and d in "0123456789":
            break
        r = ang_rumbo(d)
        if r is not None:
            d = ""
            break
        print("  escribe 0 a 9 o un rumbo (q=menu)")
    if d and d in "5678":
        r = (0.0, 180.0, 90.0, 270.0)["5678".find(d)]
    elif d == "9":
        while True:
            r = ang_rumbo(un_lee("  rumbo (N30E, NE, S...): "))
            if r is not None:
                break
            print("  rumbo no valido")
    elif d:
        ref = "1"
        if d != "0":
            print("  el angulo se mide desde:\n  1) la horizontal  2) la vertical")
            ref = un_op(2)
        r = a = num(msg)
        if d != "0":
            r = ([a, 180.0 - a, 180.0 + a, 360.0 - a] if ref == "1" else
                 [90.0 - a, 90.0 + a, 270.0 - a, 270.0 + a])[int(d) - 1]
    r = r % 360
    print("  =", r2(r, 2), "grados estandar")
    return r

# ---------- 1. VECTORES CONCURRENTES ----------

# ---------- MRU (velocidad constante) ----------


# ---------- 2. MRUA ----------

# ---------- 3. MRUA + FRICCION (derrape) ----------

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
            if abs(v2) < 1e-4 * (vf * vf + abs(2 * G * h) + 1):
                v2 = 0.0                  # se solto del reposo
            if v2 < 0:
                print("Imposible: vf^2 < 2gh, revisa datos")
                return
            v0 = sqrt(v2)
            proc.append("v0=raiz(vf^2-2gh) = " + r2(v0) + " (se tomo +)")
        if t is not None and h is not None and v0 is None and t != 0:
            v0 = (h - 0.5 * G * t * t) / t
            if abs(v0) < 1e-9 * (G * t + 1):
                v0 = 0.0
            proc.append("v0=(h-" + GHS + "t^2)/t = " + r2(v0))
    faltan = [n for n, z in [("v0y",v0),("vf",vf),("t",t),("h",h)] if z is None]
    if faltan:
        print("Me faltan datos:", faltan, "- da al menos 2")
        return
    esc = max(abs(v0), abs(vf), 1.0)
    if abs(vf - (v0 + G * t)) > 0.01 * esc or \
            abs(h - (v0 * t + 0.5 * G * t * t)) > 0.01 * max(abs(h), 1.0):
        print("OJO: te sobran datos y NO coinciden")
        print("(son de momentos distintos). Con")
        print("v0 y t: vf = " + r2(v0 + G * t) + ", h = " + r2(v0 * t + 0.5 * G * t * t))
        print("Repite con solo 2 datos del MISMO")
        di("momento (ej. v0 y t, o v0 y h).")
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
        di("it first rose", r2(v0 * v0 / (2 * G), 3), "m")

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
        di("it is the top: v = 0 at t =", r2(ts), "s")
        return
    v2 = v0 * v0 - 2 * G * y
    proc.append("v^2=v0^2-2gy = " + r6(v0) + "^2-" + G2S + "(" + r6(y) + ") = " + r6(v2))
    if v2 < 0:
        proc_print(proc)
        sep()
        di("it never gets that high (max height =", r2(hm), "m)")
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
        di("going up:   v = +" + rp(v), "m/s  (t =", r2(t1), "s)")
    di("going down: v = -" + rp(v), "m/s  (t =", r2(t2), "s)")
    print("Speed:")
    di("speed =", r2(v), "m/s")

def vertical():
    tip("arriba es +; y=0 donde sale; en la cima v=0 pero a=g")
    v0 = dato("v0 initial velocity upward (m/s, enter si no lo tienes): ")
    pre = ""
    if v0 is None:
        print("Sin v0: que dato tienes?")
        print("1) time to reach max height")
        print("2) maximum height")
        print("3) total time in the air")
        o = elige(3)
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
    print("speed =", r6(v0), "m/s")
    di("  (velocity = -" + r6(v0), "m/s, downward)")
    while True:
        sep()
        print("MAS del mismo tiro (v0=" + r6(v0) + "):")
        print("1) donde esta en un tiempo t")
        print("2) v a d metros ANTES de hmax")
        print("3) v y t a una altura y")
        print("4) t al piso X m DEBAJO")
        print("0) listo")
        op = elige(4, "", True)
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
                print("y = 0 m: back at the release level")
                di("v =", "-" + r6(v0), "m/s (velocity, going down)")
                continue
            di("y =", r2(y), "m (above the release point)")
            if y < -0.0005:
                print("  negative: BELOW the release point")
            if t == ts:
                di("v = 0 m/s: at the TOP (y = hmax)")
            else:
                print("Velocity at t =", r6(t), "s:")
                di("v =", r2(v), "m/s (velocity; - = going down)")
                if v > 0:
                    print("  + : going UP")
                else:
                    print("  - : going DOWN")
            if t > tv:
                print("  ojo: t > t vuelo; solo si cae mas abajo")
        elif op == "2":
            tip("'antes de llegar' a hmax = va SUBIENDO (+)")
            d = abs(num("d metros antes de hmax (m): "))
            if d < 0.0005:
                di("d = 0: it is the top: v = 0 at t =", r2(ts), "s")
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
                di("going up:   v = +" + rp(v), "m/s  (t =", r2(t1), "s)")
            di("going down: v = -" + rp(v), "m/s  (t =", r2(t2), "s)")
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
            print("Total time in the air (it lands")
            print(r6(h), "m below the release point):")
            print("t total =", r2(t), "s (from the throw)")
            extra = float(r2(t)) - float(r2(tv))
            di("  =", r2(tv), "s (up and back) +", r2(extra), "s (extra)")
            print("Velocity when it hits the ground:")
            di("vf = -" + rp(v), "m/s (downward)")
            if h > 0:
                tip("la otra raiz de t sale negativa: se descarta")
            else:
                tip("h=0: la otra raiz es t=0 (el lanzamiento)")

# ---------- 6. PROYECTILES ----------
def proyectil():
    print("1) con angulo (del piso o de una altura)")
    print("2) horizontal (sale de una altura)")
    sub = elige(2, None)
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
    if h < 0:
        print("h debe ser >= 0 (altura sobre el piso)")
        return
    if v0 <= 0 or abs(a) >= 90 or h == 0 and a <= 0:
        print("v0 > 0 y angulo entre -90 y 90")
        print("(desde el piso: angulo > 0)")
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
    elif vy == 0:
        print("hmax =", r2(h, 3), "m (it leaves horizontally:")
        di("  the launch point is the highest)")
    else:
        print("hmax =", r2(h, 3), "m (thrown downward:")
        di("  the launch point is the highest)")
    print("Time the ball is in the air:")
    di("t =", r2(t, 3), "s")
    print("Total horizontal distance traveled:")
    di("R =", r2(R, 3), "m")
    print("AT IMPACT:")
    print("Final velocity in the horizontal axis:")
    di("vx =", r2(vx, 3), "m/s (constant)")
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
        op = elige(1, "", True)
        if op == "0":
            return
        if op != "1":
            print("opcion no valida (0 = listo)")
            continue
        sep()
        t = num("t time (s): ")
        if abs(t - tc) < 0.0005:
            t = tc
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
        di("  vx (horizontal velocity) = v0x = " + r2(vx) + " m/s (constant)")
        di("  vy (vertical velocity) = v0y-g*t = " + r6(vy) + "-" + GS + "(" + r6(t) + ") = " + r2(vyt) + " m/s")
        di("  v (magnitude of the velocity) = raiz(vx^2+vy^2) = raiz(" + r6(vx) + "^2+" + rp(vyt) + "^2) = " + r2(v) + " m/s")
        sep()
        if t > tc * (1 + 1e-9):
            print("OJO: ya toco el piso en t =", r2(tc), "s")
            di("  (estos numeros siguen la parabola)")
        print("Position in X and Y at t =", r6(t), "s:")
        print("x =", r2(x), "m (horizontal)")
        if h > 0:
            print("y =", r2(y), "m (from the launch point)")
            di("  height above the ground =", r2(h + y), "m")
        else:
            di("y =", r2(y), "m (vertical)")
        print("Velocity components:")
        print("vx =", r2(vx), "m/s (constant)")
        di("vy =", r2(vyt), "m/s", "(going up)" if vyt > 0 else "(going down)" if vyt < 0 else "(at the top)")
        print("Magnitude of the velocity at t =", r6(t), "s:")
        print("|v| =", r2(v), "m/s")
        di("  at", r2(ang, 2), "degrees", "above" if vyt > 0 else "below", "the horizontal")

def proy_horizontal():
    tip("sale HORIZONTAL: v0y=0; el tiempo lo manda la altura")
    tip("dame 2 de: v0, h, R (vacio lo que no tengas)")
    v0 = dato("v0 initial horizontal velocity (m/s): ")
    h = dato("h height (m): ")
    R = dato("R horizontal distance it travels (m): ")
    proc = []
    if h is not None and h <= 0:
        print("h debe ser > 0 (altura sobre el piso)")
        return
    if v0 is not None and h is not None:
        R = None                      # con v0 y h el R sale solo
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
        if t <= 0:
            print("R y v0 deben ser > 0")
            return
        proc.append("t=R/v0 = " + r2(R) + "/" + rp(v0) + " = " + r2(t))
        h = 0.5 * G * t * t
        proc.append("h=.5gt^2 = " + GHS + "(" + r6(t) + ")^2 = " + r2(h))
    else:
        print("Necesito 2 de los 3 datos (v0, h, R)")
        return
    vfy = G * t
    vf = sqrt(v0 * v0 + vfy * vfy)
    angc = degrees(atan2(vfy, v0))
    proc.append("vx (final horizontal velocity) = v0 = " + r2(v0) + " m/s (constant: ax = 0)")
    proc.append("vfy=g*t = " + GS + "(" + r6(t) + ") = " + r2(vfy))
    proc.append("vf (resultant velocity at impact) = raiz(vx^2+vfy^2) = raiz(" + rp(v0) + "^2+" + r6(vfy) + "^2) = " + r2(vf) + " m/s")
    proc.append("ang (angle below the horizontal) = atan(vfy/vx) = " + r2(angc, 2) + " degrees")
    sep()
    proc_print(proc)
    sep()
    print("WHEN IT LEAVES THE EDGE (t = 0):")
    print("Initial velocity in the horizontal axis:")
    di("v0x = v0 =", r2(v0, 3), "m/s")
    print("Initial velocity in the vertical axis:")
    di("v0y = 0 m/s (leaves horizontally)")
    print("Horizontal acceleration:")
    di("ax = 0 m/s2 (no horizontal force)")
    print("Vertical acceleration:")
    di("ay = -" + GS + " m/s2 (g, downward)")
    print("FALL:")
    print("Height:")
    di("h  =", r2(h, 3), "m")
    print("Time to hit the ground:")
    di("t  =", r2(t, 3), "s")
    print("Distance from the building where")
    print("it hits the ground:")
    di("R  =", r2(R, 3), "m")
    print("AT IMPACT:")
    print("Final velocity in the horizontal axis:")
    di("vx =", r2(v0, 3), "m/s (constant)")
    print("Final velocity in the vertical axis:")
    print("vfy =", r2(vfy, 3), "m/s")
    di("  downward: vy = -" + r2(vfy, 3), "m/s")
    print("Resultant velocity at the instant it")
    print("strikes the ground (magnitude):")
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
        op = elige(4, "", True)
        if op == "0":
            return
        if op not in ("1", "2", "3", "4"):
            print("opcion no valida (0 = listo)")
            continue
        sep()
        proc = []
        if op == "1":
            t = num("t time (s): ")
            if abs(t - tc) < 0.0005:
                t = tc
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
        proc.append("vx (horizontal velocity) = v0 = " + r2(v0) + " m/s (constant)")
        proc.append("vy=g*t = " + GS + "(" + r6(t) + ") = " + r2(vy))
        proc.append("v (resultant velocity) = raiz(vx^2+vy^2) = raiz(" + rp(v0) + "^2+" + r6(vy) + "^2) = " + r2(v) + " m/s")
        proc_print(proc)
        sep()
        if t > tc * (1 + 1e-9):
            print("OJO: ya toco el piso en t =", r2(tc), "s")
            di("  (estos numeros siguen la parabola)")
        print("Time:")
        di("t =", r2(t), "s (from the launch)")
        print("Position in X (horizontal):")
        di("x =", r2(x), "m")
        print("Position in Y (from the launch point):")
        print("y =", r2(-dy), "m")
        di("  height above the ground =", r2(h - dy), "m")
        print("Velocity components:")
        print("vx =", r2(v0), "m/s (constant)")
        di("vy =", r2(-vy), "m/s (downward)")
        print("Acceleration:")
        di("ax = 0, ay = -" + GS + " m/s2 (constant)")
        print("Resultant velocity at t =", r6(t), "s:")
        print("|v| =", r2(v), "m/s")
        di("  at", r2(ang, 2), "degrees below the horizontal")

# ---------- 7. PLANO HORIZONTAL ----------
def nw_linea(izq, der):
    # renglon de las fuerzas en x del DCL: 'Fwx, f <-[m]-> F' ([m] fijo)
    # (MicroPython 1.11 no tiene str.rjust)
    s = (", ".join(izq) + " <-") if izq else ""
    return " " * (12 - len(s)) + s + "[m]" + ("-> " + ", ".join(der) if der else "")

def nw_ley(a):
    if abs(a) < 1e-9:
        print("a = 0 -> First Law: Sum F = 0")
    else:
        print("a != 0 -> Second Law: Sum F = ma")

def nw_neta():
    # fuerza neta en x: Sum F, a = Sum F/m y que ley de Newton aplica
    tip("+ = derecha, - = izquierda")
    k = int(num("how many forces along x? "))
    if not 1 <= k <= 8:
        print("entre 1 y 8 fuerzas")
        return
    fs = []
    for i in range(k):
        print("Force F" + str(i + 1) + ":")
        fs.append(num("F (N, - si va a la izq): "))
    m = dato("m mass (kg, enter si no): ")
    S = 0.0
    izq = []
    der = []
    su = ""
    for i in range(k):
        S = S + fs[i]
        if fs[i] > 0:
            der.append("F" + str(i + 1))
        elif fs[i] < 0:
            izq.append("F" + str(i + 1))
        su = su + ("+" if i else "") + ("(" + r6(fs[i]) + ")" if fs[i] < 0 else r6(fs[i]))
    if abs(S) < 1e-9 * max([1.0] + [abs(x) for x in fs]):
        S = 0.0
    print("FREE-BODY DIAGRAM:")
    print(" " * 13 + "N")
    print(" " * 13 + "^")
    print(nw_linea(izq, der))
    print(" " * 13 + "v")
    di(" " * 13 + "Fw (weight)")
    print("PROCEDIMIENTO:")
    di("  Sum F (net force) = " + " + ".join(["F" + str(i + 1) for i in range(k)]) + " = " + su + " = " + r2(S) + " N")
    if m:
        di("  a (acceleration) = Sum F/m = " + r6(S) + "/" + r6(m) + " = " + r2(S / m) + " m/s2")
    sep()
    print("Net force:")
    di("Sum F =", r2(S, 3), "N")
    if m:
        print("Acceleration:")
        di("a =", r2(S / m, 3), "m/s2")
    if S == 0:
        print("Sum F = 0 -> Newton's First Law:")
        print("at rest or constant velocity")
        di("(equilibrium, a = 0)")
    else:
        print("Sum F != 0 -> Newton's Second Law:")
        print("Sum F = ma: it accelerates to the")
        di("right" if S > 0 else "left", "(toward the larger force)")

def nw_conceptos():
    print("1st Law (inertia): Sum F = 0 ->")
    print(" at rest or constant velocity")
    print("2nd Law: Sum F = ma (a along Sum F)")
    print("3rd Law: action = -reaction")
    print(" (equal, opposite, on other body)")
    di("Fw = mg (weight); m = mass (kg)")
    print("N: perpendicular to the surface")
    print("f = mu*N: more mu or more N ->")
    print(" more friction -> decelerates more")
    print("more friction: rougher surface or")
    print(" bigger N (push it down)")
    print("at rest: static, fs <= mu s*N")
    di("moving: kinetic, fk = mu k*N")

def nw_comp(s, g, ver, x):
    # componente de la tension s con el angulo como lo dieron:
    # x: horizontal (cos desde la horizontal, sin desde la vertical)
    return s + "*" + ("cos" if x != ver else "sin") + "(" + r6(g) + ")"

def nw_masa():
    # como pedir_masa, pero avisa si dieron el peso: (m, True)
    print("te dan: 1) la masa (kg)  2) el peso (N)")
    r = elige(2)
    if r == "2":
        W = pos("W weight (N): ")
        print("  m = Fw/g = " + r6(W) + "/" + GS + " = " + r2(W / G) + " kg")
        return W / G, True
    return pos("m mass (kg): "), False

def nw_suma(ts):
    # [(signo, simbolo, valor)] -> ('ma + Fwx - f', '2(2)+9.81-3.06'),
    # primero los positivos
    fo = ""
    su = ""
    for pos in (True, False):
        for s, n, v in ts:
            if (s > 0) == pos:
                if fo:
                    fo = fo + (" + " if pos else " - ") + n
                    su = su + ("+" if pos else "-") + v
                else:
                    fo = n if pos else "-" + n
                    su = v if pos else "-" + v
    return fo, su

def nw_nf(Fwy, Fper, sN, phi, mu, fdada, fk):
    # N y f (pasos); None si N < 0
    N = Fwy - sN * Fper
    if phi != 0:
        s = "-" if sN > 0 else "+"
        print("  Sum Fy = 0:  N " + ("+" if sN > 0 else "-") + " Fper - Fwy = 0")
        di("  N (normal force) = Fwy " + s + " Fper = " + r6(Fwy) + s + ("(" + r6(Fper) + ")" if Fper < 0 else r6(Fper)) + " = " + r2(N) + " N")
    else:
        print("  Sum Fy = 0:  N - Fwy = 0")
        di("  N (normal force) = Fwy = " + r2(N) + " N")
    if N < 0:
        print("Ojo: N < 0: F lo despega de la rampa")
        return None
    if fdada is not None:
        return N, fdada
    if fk == "1":
        di("  f (friction force) = mu*N = " + r6(mu) + "(" + r6(N) + ") = " + r2(mu * N) + " N")
    return N, mu * N

def nw_quieto(m, W, th, Fwx, Fwy, dW, cte):
    # en reposo (friccion estatica) o bajando a velocidad constante
    # (cinetica): a = 0, f = Fwx, N = Fwy
    dcl_rampa(False, False)
    pasos_peso(m, W, th, Fwx, Fwy, dW)
    k = "fk" if cte else "fs"
    nom = "kinetic" if cte else "static"
    print("  Sum Fy = 0:  N - Fwy = 0")
    di("  N (normal force) = Fwy = " + r2(Fwy) + " N")
    print("  Sum Fx = 0 (a = 0):  " + k + " - Fwx = 0")
    di("  " + k + " (" + nom + " friction force) = Fwx = " + r2(Fwx) + " N")
    if cte:
        di("  mu k (kinetic friction coefficient) = fk/N = Fwx/Fwy = tan(" + r6(th) + ") = " + r2(tan(radians(th)), 4))
    sep()
    print("Fwy component:")
    di("Fwy =", r2(Fwy, 3), "N")
    print("Normal force:")
    di("N =", r2(Fwy, 3), "N")
    print("Fwx component:")
    di("Fwx =", r2(Fwx, 3), "N")
    if cte:
        print("Kinetic friction force:")
        di("fk =", r2(Fwx, 3), "N (up the ramp)")
        print("Coefficient of kinetic friction:")
        di("mu k =", r2(tan(radians(th)), 4))
    else:
        print("Static friction force:")
        di("fs =", r2(Fwx, 3), "N (holds it, up the ramp)")
        print("mu s minimo para que no resbale:")
        di("mu s = tan(ang) =", r2(tan(radians(th)), 4))
    nw_ley(0)

def horizontal():
    print("1) caja jalada/empujada en piso")
    print("2) elevador (bascula): N = m(g +- a)")
    print("3) fuerza neta (Sum F) y que ley")
    print("4) conceptos (leyes, friccion)")
    s = elige(4)
    if s.strip() == "3":
        nw_neta()
        return
    if s.strip() == "4":
        nw_conceptos()
        return
    if s == "2":
        tip("la bascula marca la NORMAL, no el peso")
        m = num("m mass (kg): ")
        a = num("a acceleration (m/s2, 0 si va constante): ")
        print("la ACELERACION apunta hacia:")
        print("1) ARRIBA (sube acelerando o")
        print("   baja frenando)")
        print("2) ABAJO (baja acelerando o")
        print("   sube frenando)")
        d = elige(2, None)
        if d == "2":
            N = m * (G - a)
            di("PROCEDIMIENTO:  N = m(g - a) = " + r2(m) + "(" + GS + "-" + rp(a) + ") = " + r2(N) + " N")
        else:
            N = m * (G + a)
            di("PROCEDIMIENTO:  N = m(g + a) = " + r2(m) + "(" + GS + "+" + rp(a) + ") = " + r2(N) + " N")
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
    r = elige(2)
    if r == "2":
        W = pos("W weight (N): ")
        m = W / G
        print("  m = W/g = " + r6(W) + "/" + GS + " = " + r2(m) + " kg")
        return m
    return pos("m mass (kg): ")

def dcl_piso(empuja, conF, ang=None):
    # ang (opcional): el angulo de F con la horizontal
    print("FREE-BODY DIAGRAM:")
    print("            N")
    print("            ^")
    c = "  f <----- [m]"
    t = "" if ang is None else "  " + r6(ang) + " deg " + ("below" if empuja else "above")
    if conF and ang == 0:
        c = c + " -----> F"
    elif conF and empuja:
        print("       F \\  |")
        print("          \\ |" + t)
    elif conF:
        print("            |   / F")
        print("            |  /" + t)
    print(c)
    print("            |")
    print("            v")
    di("            Fw (weight)")

def piso_caja():
    tip("N NO es mg cuando F tiene angulo")
    print("Que te piden?")
    print("1) la aceleracion a")
    print("2) el coeficiente de friccion mu")
    print("3) la fuerza F que hace falta")
    print("4) el angulo de F (te dan F y f)")
    q = elige(4)
    if q not in ("1", "2", "3", "4"):
        print("opcion no valida")
        return
    m = pedir_masa()
    W = m * G
    print("1) F jala (angulo ARRIBA de la horizontal)")
    print("2) F empuja (angulo ABAJO de la horizontal)")
    d = elige(2)
    empuja = d == "2" or d == "e"
    sg = 1.0 if empuja else -1.0       # N = Fw + sg*Fy
    signo = "+" if empuja else "-"
    a_ = None
    F = 1.0
    if q != "4":
        a_ = num("angle of F with the horizontal (degrees, 0 si horizontal): ")
    if q == "1":
        F = num("F applied force (N): ")
        mu = abs(num("mu k kinetic friction coefficient: "))
    elif q == "2":
        F = num("F applied force (N): ")
        ac = num("a acceleration (m/s2, 0 si velocidad constante): ")
    elif q == "3":
        mu = abs(num("mu k kinetic friction coefficient: "))
        ac = num("a acceleration (m/s2, 0 si velocidad constante): ")
    else:
        F = num("F applied force (N): ")
        f = abs(num("f friction force (N): "))
        ac = num("a acceleration (m/s2, 0 si velocidad constante): ")
    dcl_piso(empuja, F != 0, a_)
    print("PROCEDIMIENTO:")
    di("  Fw (weight) = mg = " + r6(m) + "(" + GS + ") = " + r2(W) + " N")
    if q == "3":
        den = cos(radians(a_)) - sg * mu * sin(radians(a_))
        if den <= 0:
            print("con ese angulo y mu ninguna F lo mueve")
            return
        F = (m * ac + mu * W) / den
        print("  Sum Fy = 0:  N = Fw " + signo + " F*sin(" + r6(a_) + ")")
        print("  Sum Fx = ma:  F*cos(" + r6(a_) + ") - mu*N = ma")
        print("  F*cos(" + r6(a_) + ") - mu(Fw " + signo + " F*sin(" + r6(a_) + ")) = ma")
        di("  F (applied force) = (ma + mu*Fw)/(cos(" + r6(a_) + ") " + ("-" if empuja else "+") + " mu*sin(" + r6(a_) + ")) = (" + r6(m * ac) + "+" + r6(mu * W) + ")/" + r6(den) + " = " + r2(F) + " N")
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
    if F == 0:
        print("  Sum Fy = 0:  N - Fw = 0")
        di("  N (normal force) = Fw = " + r2(N) + " N")
    else:
        di("  Fx (horizontal component of F) = F*cos(" + r6(a_) + ") = " + r6(F) + "cos(" + r6(a_) + ") = " + r2(Fx) + " N")
        di("  Fy (vertical component of F) = F*sin(" + r6(a_) + ") = " + r6(F) + "sin(" + r6(a_) + ") = " + r2(Fy) + " N")
        if empuja:
            print("  Sum Fy = 0:  N - Fw - Fy = 0")
            di("  N (normal force) = Fw + Fy = " + r6(W) + "+" + r6(Fy) + " = " + r2(N) + " N")
        else:
            print("  Sum Fy = 0:  N + Fy - Fw = 0")
            di("  N (normal force) = Fw - Fy = " + r6(W) + "-" + r6(Fy) + " = " + r2(N) + " N")
    if N <= 0:
        print("Ojo: N <= 0: F lo levanta del piso")
        return
    if q in ("1", "3"):
        f = mu * N
        di("  f (friction force) = mu*N = " + r6(mu) + "(" + r6(N) + ") = " + r2(f) + " N")
    if q == "1":
        ac = (Fx - f) / m
        if F == 0:
            print("  Sum Fx = ma:  -f = ma")
            di("  a (acceleration) = -f/m = -" + r6(f) + "/" + r6(m) + " = " + r2(ac) + " m/s2")
        else:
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
    print("Fw (weight) =", r2(W), "N, down")
    print("N (normal force) =", r2(N), "N, up")
    if F != 0:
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
        print("Coefficient of kinetic friction:")
        di("mu =", r2(mu, 4))
    if q == "1":
        print("Friction force:")
        di("f =", r2(f, 3), "N")
        print("Acceleration:")
        di("a =", r2(ac, 3), "m/s2")
        if ac < 0 and F == 0:
            print("a < 0: friction slows it down")
        elif ac < 0:
            print("Ojo: Fx < f: revisa si siquiera arranca (estatica)")
    nw_ley(ac)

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
    s = elige(3)
    if s == "1":
        eq_dos_cuerdas()
    elif s == "2":
        eq_cuerda_horizontal()
    elif s == "3":
        eq_general()
    else:
        print("opcion no valida")

def ang_techo(nombre, todo=False):
    # angulo de una cuerda con el techo (horizontal); con todo=True
    # regresa (con la horizontal, como lo dieron, si fue desde la vertical)
    a = num("angle of " + nombre + " (degrees): ")
    print("  medido desde: 1) el techo/horizontal")
    print("                2) la vertical/el poste")
    r = elige(2)
    h = a
    if r == "2":
        h = 90 - a
        print("  con la horizontal:", r2(h, 2), "grados")
    if todo:
        return h, a, r == "2"
    return h

def pedir_peso():
    # el peso en N, o la masa (Fw = mg)
    print("te dan: 1) el peso (N)  2) la masa (kg)")
    r = elige(2)
    if r == "2":
        m = pos("m mass (kg): ")
        W = m * G
        print("  Fw = mg = " + r6(m) + "(" + GS + ") = " + r2(W) + " N")
        return W
    return num("W weight of the object (N): ")

def eq_dos_cuerdas():
    print("nombres (izquierda, derecha):")
    print("1) A, B   2) T1, T2   3) T2, T1")
    r = elige(3)
    nI, nD = "A", "B"
    if r == "2":
        nI, nD = "T1", "T2"
    elif r == "3":
        nI, nD = "T2", "T1"
    cu = len(nI) == 1                  # A/B: TA, TB y 'rope A'
    sI = "T" + nI if cu else nI
    sD = "T" + nD if cu else nD
    rI = ("rope " if cu else "") + nI
    rD = ("rope " if cu else "") + nD
    W = pedir_peso()
    a, ga, va = ang_techo(rI + " (left)", True)
    b, gb, vb = ang_techo(rD + " (right)", True)
    den = sin(radians(a + b))
    if abs(den) < 1e-12:
        print("cuerdas paralelas: asi no se puede")
        print("(1 cuerda vertical: T = Fw)")
        return
    TA = W * cos(radians(b)) / den
    TB = W * cos(radians(a)) / den
    print("FREE-BODY DIAGRAM:")
    print(" " + sI + " \\       / " + sD)
    print("     \\     /")
    print("      \\   /")
    print("       [m]")
    print("        |")
    print("        v Fw (weight)")
    print(sI + " (left): " + r6(ga) + " deg from " + ("vertical" if va else "horizontal"))
    di(sD + " (right): " + r6(gb) + " deg from " + ("vertical" if vb else "horizontal"))
    print("PROCEDIMIENTO:")
    di("  Sum Fx = 0: " + nw_comp(sD, gb, vb, True) + " - " + nw_comp(sI, ga, va, True) + " = 0")
    di("  Sum Fy = 0: " + nw_comp(sI, ga, va, False) + " + " + nw_comp(sD, gb, vb, False) + " - Fw = 0")
    sistema2(-cos(radians(a)), cos(radians(b)), 0.0,
             sin(radians(a)), sin(radians(b)), W,
             sI, sD, "tension in " + (rI if cu else "the left rope"),
             "tension in " + (rD if cu else "the right rope"), "N")
    sep()
    print(("Tension in rope " if cu else "Tension ") + nI + ":")
    di(sI + " =", r2(TA, 3), "N (left)")
    print(("Tension in rope " if cu else "Tension ") + nD + ":")
    di(sD + " =", r2(TB, 3), "N (right)")
    if abs(TA - TB) > 1e-9 * max(TA, TB):
        g_, l_ = (sI, sD) if TA > TB else (sD, sI)
        print("Which is greater? " + g_ + " > " + l_)
        print(g_ + " is the steeper rope (bigger")
        print("angle with the horizontal), so it")
        di("supports more of the weight")
    else:
        di("Same angle: " + sI + " = " + sD)

def eq_cuerda_horizontal():
    tip("la cuerda lo sostiene; F lo jala de lado (horizontal)")
    print("que dato te dan?")
    print("1) el peso o la masa  2) la fuerza F")
    k = elige(2)
    if k == "2":
        F = abs(num("F horizontal force (N): "))
    else:
        W = pedir_peso()
    print("angulo de la cuerda medido desde:")
    print("1) la vertical (el poste)  2) la horizontal")
    hz = elige(2) == "2"
    th = num("angle of the rope (degrees): ")
    # las ecuaciones van con el angulo como lo dieron (como la maestra):
    # desde la horizontal: T sin = Fw, T cos = F; desde la vertical al reves
    cy = sin(radians(th)) if hz else cos(radians(th))
    cx = cos(radians(th)) if hz else sin(radians(th))
    fy = ("sin(" if hz else "cos(") + r6(th) + ")"
    fx = ("cos(" if hz else "sin(") + r6(th) + ")"
    if cx <= 1e-12 or cy <= 1e-12:
        print("con ese angulo no se puede (cuerda")
        print("horizontal o vertical)")
        return
    print("FREE-BODY DIAGRAM:")
    print(" T")
    print("  \\")
    print("   \\  " + r6(th) + " deg from the " + ("horizontal" if hz else "vertical"))
    print("    \\")
    print("    [m] ---> F")
    print("     |")
    di("     v Fw (weight)")
    print("PROCEDIMIENTO:")
    if k == "2":
        T = F / cx
        W = T * cy
        di("  Sum Fx = 0: F - T*" + fx + " = 0")
        di("  T (tension in the rope) = F/" + fx + " = " + r6(F) + "/" + fx + " = " + r2(T) + " N")
        di("  Sum Fy = 0: T*" + fy + " - Fw = 0")
        di("  Fw (weight) = T*" + fy + " = " + r6(T) + fy + " = " + r2(W) + " N")
        di("  m (mass) = Fw/g = " + r6(W) + "/" + GS + " = " + r2(W / G) + " kg")
    else:
        T = W / cy
        F = T * cx
        di("  Sum Fy = 0: T*" + fy + " - Fw = 0")
        di("  T (tension in the rope) = Fw/" + fy + " = " + r6(W) + "/" + fy + " = " + r2(T) + " N")
        di("  Sum Fx = 0: F - T*" + fx + " = 0")
        di("  F (horizontal force) = T*" + fx + " = " + r6(T) + fx + " = " + r2(F) + " N")
    sep()
    print("Magnitude of the tension T in the rope:")
    di("T =", r2(T, 3), "N")
    print("Magnitude of F:")
    di("F =", r2(F, 3), "N")
    if k == "2":
        print("Weight and mass:")
        di("Fw =", r2(W, 3), "N,  m =", r2(W / G, 3), "kg")

def eq_general():
    tip("suma de fuerzas = 0; A y B = las que NO conoces")
    tip("direccion: arriba-izq, abajo... y su angulo")
    k = int(num("cuantas fuerzas CONOCIDAS (peso incluido)? "))
    if not 0 <= k <= 8:
        print("entre 0 y 8 fuerzas")
        return
    Sx = 0.0
    Sy = 0.0
    kn = []
    for q in range(k):
        print("Fuerza conocida", q + 1, "(el peso: 8 abajo)")
        m = num("  magnitude (N): ")
        g = pedir_angulo("  angle (degrees): ")
        kn.append((m, g))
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
    print("FREE-BODY DIAGRAM (forces on [m]):")
    for q in range(k):
        print(" F" + str(q + 1) + " = " + r2(kn[q][0]) + " N at " + r2(kn[q][1], 2) + " deg")
    print(" A = ? at " + r2(da, 2) + " deg")
    print(" B = ? at " + r2(db, 2) + " deg")
    di("(deg from +x, counterclockwise)")
    print("PROCEDIMIENTO:")
    di("  Sum Fx (known forces) = " + r2(Sx) + " N")
    di("  Sum Fy (known forces) = " + r2(Sy) + " N")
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
def dcl_rampa(conF, sube, sF=None, phi=0.0, sN=1.0, cf=True):
    # DCL con ejes girados: derecha = rampa arriba, arriba = sale de la
    # rampa. sF: +1 F apunta rampa arriba; sN: +1 F se separa de la rampa
    if sF is None:
        sF = 1.0 if sube else -1.0
    dg = conF and phi != 0
    t1 = " " * 13 + "N"
    t2 = " " * 13 + "^"
    t3 = " " * 13 + "|"
    b1 = t3
    b2 = " " * 13 + "v Fwy"
    izq = ["Fwx"]
    der = []
    if cf:
        (izq if sube else der).append("f")
    if conF and not dg:
        (der if sF > 0 else izq).append("F")
    if dg and sN > 0 and sF > 0:
        t1 += "   F"
        t2 += "  /"
        t3 += " /"
    elif dg and sN > 0:
        t1 = " " * 9 + "F   N"
        t2 = " " * 10 + "\\  ^"
        t3 = " " * 11 + "\\ |"
    elif dg and sF > 0:
        b1 += " \\"
        b2 = " " * 9 + "Fwy v  \\ F"
    elif dg:
        b1 = " " * 11 + "/ |"
        b2 = " " * 8 + "F /  v Fwy"
    print("FREE-BODY DIAGRAM (right = up ramp):")
    print(t1)
    print(t2)
    print(t3)
    print(nw_linea(izq, der))
    print(b1)
    print(b2)
    if conF:
        print("F (" + (r6(phi) + " deg with ramp" if phi else "parallel") + "): " + ("up" if sF > 0 else "down") + " the ramp")
    di("Fwx, Fwy = components of Fw = mg")

def pasos_peso(m, W, th, Fwx, Fwy, dW=False):
    # dW: dieron el peso (no se hace la vuelta m = W/g -> mg)
    print("PROCEDIMIENTO:")
    if dW:
        di("  Fw (weight) = " + r2(W) + " N (given)")
    else:
        di("  Fw (weight) = mg = " + r6(m) + "(" + GS + ") = " + r2(W) + " N")
    di("  Fwx (weight along the ramp) = Fw*sin(" + r6(th) + ") = " + r6(W) + "sin(" + r6(th) + ") = " + r2(Fwx) + " N")
    di("  Fwy (weight into the ramp) = Fw*cos(" + r6(th) + ") = " + r6(W) + "cos(" + r6(th) + ") = " + r2(Fwy) + " N")

def inclinado():
    tip("x a lo largo de la rampa; + = hacia donde se mueve")
    th = num("ramp angle with the horizontal (degrees): ")
    m, dW = nw_masa()
    W = m * G
    Fwx = W * sin(radians(th))
    Fwy = W * cos(radians(th))
    print("Que pasa?")
    print("1) baja solo (sin fuerza aplicada)")
    print("2) lo jalan/empujan con una F")
    print("3) esta en reposo (quieto)")
    print("4) baja a velocidad constante")
    caso = elige(4, None)
    if caso in ("3", "4"):
        nw_quieto(m, W, th, Fwx, Fwy, dW, caso == "4")
        return
    F = 0.0
    phi = 0.0
    sF = 1.0      # +1: F apunta rampa arriba
    sN = 1.0      # +1: F se separa de la rampa (alivia N)
    dirm = -1.0   # -1: baja, +1: sube
    q = "1"
    if caso == "2":
        print("F apunta: 1) rampa ARRIBA  2) rampa ABAJO")
        sF = -1.0 if elige(2) == "2" else 1.0
        phi = num("angle of F with the ramp (degrees, 0 si paralela): ")
        if phi != 0:
            print("F: 1) se separa de la rampa (jala)")
            print("   2) aprieta contra la rampa (empuja)")
            sN = -1.0 if elige(2) == "2" else 1.0
        print("el cuerpo: 1) sube  2) baja")
        dirm = -1.0 if elige(2) == "2" else 1.0
        print("Que te piden?")
        print("1) la aceleracion (te dan F)")
        print("2) la F que hace falta (te dan a)")
        q = elige(2)
        if q == "2":
            ac = num("a acceleration (m/s2, 0 si velocidad constante): ")
        else:
            F = num("F applied force (N): ")
    print("friccion: 1) me dan mu  2) me dan la fuerza f")
    print("          3) no hay friccion")
    fk = elige(3, None)
    mu = 0.0
    fdada = None
    if fk == "1":
        mu = abs(num("mu k kinetic friction coefficient: "))
    elif fk == "2":
        fdada = abs(num("f friction force (N): "))
    sube = dirm > 0
    kk = dirm * sF       # +1: F va hacia donde se mueve el cuerpo
    hayf = fk in ("1", "2")
    cp = cos(radians(phi))
    sp = sin(radians(phi))
    ap = "(" + r6(phi) + ")"
    P = "F" if phi == 0 else "Fpar"
    eje = "up" if sube else "down"
    # Sum Fx = ma con x+ = hacia donde se mueve
    ts = [(-dirm, "Fwx", "")]
    if caso == "2":
        ts.append((kk, P, ""))
    if hayf:
        ts.append((-1, "f", ""))
    ec = nw_suma(ts)[0] + " = ma"
    dcl_rampa(caso == "2", sube, sF, phi, sN, hayf)
    pasos_peso(m, W, th, Fwx, Fwy, dW)
    Nf = None
    if q == "2":
        a = ac
        ma = r6(m) + "(" + r6(a) + ")"
        if phi == 0:
            Nf = nw_nf(Fwy, 0.0, sN, 0, mu, fdada, fk)
            if Nf is None:
                return
        if fdada is None and fk == "1" and phi != 0:
            # f = mu*N y N depende de F: se despeja F de las dos sumas
            nF = "Fwy " + ("-" if sN > 0 else "+") + " F*sin" + ap
            print("  Sum Fy = 0:  N = " + nF)
            print("  f = mu*N = mu(" + nF + ")")
            print("  Sum Fx = ma (x+ = " + eje + " the ramp):")
            di("    " + ec.replace(P, "F*cos" + ap).replace(" - f", " - mu(" + nF + ")"))
            den = kk * cp + mu * sN * sp
            if abs(den) < 1e-12:
                print("con ese angulo F no sirve para moverlo")
                return
            F = (m * a + dirm * Fwx + mu * Fwy) / den
            fo, su = nw_suma([(1, "ma", ma), (dirm, "Fwx", r6(Fwx)), (1, "mu*Fwy", r6(mu) + "(" + r6(Fwy) + ")")])
            fd, sd = nw_suma([(kk, "cos" + ap, r6(cp)), (sN, "mu*sin" + ap, r6(mu * sp))])
            di("  F (applied force) = (" + fo + ")/(" + fd + ") = (" + su + ")/(" + sd + ") = " + r2(F) + " N")
        else:
            f = Nf[1] if Nf else (fdada if fdada is not None else 0.0)
            print("  Sum Fx = ma (x+ = " + eje + " the ramp):")
            di("    " + ec)
            if abs(cp) < 1e-12:
                print("con ese angulo F no sirve para moverlo")
                return
            F = kk * (m * a + dirm * Fwx + f) / cp
            tf = [(kk, "ma", ma), (kk * dirm, "Fwx", r6(Fwx))]
            if hayf:
                tf.append((kk, "f", r6(f)))
            fo, su = nw_suma(tf)
            if phi == 0:
                di("  F (applied force) = " + fo + " = " + su + " = " + r2(F) + " N")
            else:
                di("  F (applied force) = (" + fo + ")/cos" + ap + " = (" + su + ")/" + r6(cp) + " = " + r2(F) + " N")
    Fpar = F * cp
    Fper = F * sp
    if caso == "2" and phi != 0:
        di("  Fpar (F along the ramp) = F*cos" + ap + " = " + r6(F) + "cos" + ap + " = " + r2(Fpar) + " N")
        di("  Fper (F perpendicular) = F*sin" + ap + " = " + r6(F) + "sin" + ap + " = " + r2(Fper) + " N")
    if Nf is None:
        Nf = nw_nf(Fwy, Fper, sN, phi, mu, fdada, fk)
        if Nf is None:
            return
    N, f = Nf
    if q != "2":
        print("  Sum Fx = ma (x+ = " + eje + " the ramp):")
        di("    " + ec)
        a = (dirm * (sF * Fpar - Fwx) - f) / m
        ts = [(-dirm, "Fwx", r6(Fwx))]
        if caso == "2":
            ts.append((kk, P, r6(Fpar)))
        if hayf:
            ts.append((-1, "f", r6(f)))
        fo, su = nw_suma(ts)
        di("  a (acceleration) = (" + fo + ")/m = (" + su + ")/" + r6(m) + " = " + r2(a) + " m/s2")
    sep()
    print("Normal force:")
    di("N =", r2(N, 3), "N")
    if hayf:
        print("Friction force:")
        di("f =", r2(f, 3), "N (" + ("down" if sube else "up") + " the ramp)")
    if q == "2":
        print("Force required:")
        di("F =", r2(F, 3), "N")
        if F < 0:
            print("Ojo: F negativa = tendria que apuntar")
            print("al reves")
    else:
        print("Acceleration (" + eje + " the ramp):")
        di("a =", r2(a, 3), "m/s2")
        if a < 0 and caso != "2":
            print("NO desliza: la friccion lo detiene")
            print("tan(ang) = " + r2(tan(radians(th)), 4) + " <= mu = " + r2(mu, 4) if fk == "1" else "(f >= Fwx)")
            return
        if a < 0:
            # hacia el otro lado la friccion cambia de sentido
            a2 = (-dirm * (sF * Fpar - Fwx) - f) / m
            if a2 > 0:
                print("a < 0: con esos datos se mueve")
                print("AL REVES (" + ("baja" if sube else "sube") + "). Repite y elige")
                print("'el cuerpo: " + ("2) baja" if sube else "1) sube") + "': a = " + r2(a2) + " m/s2")
            else:
                print("a < 0: frena (si ya se movia); si")
                print("parte de reposo, no arranca")
            return
    nw_ley(a)
    rampa_mov(a, mu if (fk == "1" and not sube) else None, m, sube)

def rampa_mov(a, mu, m=None, sube=False):
    # velocidades y tiempos con la a de la rampa (MRUA); mu: sigue en el
    # piso hasta detenerse
    print("Velocidad/tiempo? (enter = no)")
    v0 = dato("v0 initial velocity (m/s, enter = 0): ")
    if v0 is None:
        v0 = 0.0
    L = dato("L length of the ramp (m, enter si no): ")
    toda = True
    if L is not None:
        print("L es: 1) toda la rampa (enter)")
        print("      2) solo un tramo")
        toda = elige(2, "") != "2"
    t = dato("t time (s, enter si no): ")
    if L is not None:
        print("PROCEDIMIENTO:")
        v2 = v0 * v0 + 2 * a * L
        if v2 < 0:
            d = -v0 * v0 / (2 * a)
            di("  d (distance) = -v0^2/(2a) = -" + rp(v0) + "^2/(2(" + r6(a) + ")) = " + r2(d) + " m")
            print("Se detiene antes de recorrer L:")
            di("d =", r2(d, 3), "m (where it stops)")
        else:
            vf = sqrt(v2)
            di("  vf (final velocity) = raiz(v0^2+2aL) = raiz(" + rp(v0) + "^2+2(" + r6(a) + ")(" + r6(L) + ")) = " + r2(vf) + " m/s")
            tt = None
            if a != 0:
                tt = (vf - v0) / a
                di("  t (time) = (vf-v0)/a = (" + r6(vf) + "-" + rp(v0) + ")/" + r6(a) + " = " + r2(tt) + " s")
            elif v0 > 0:
                tt = L / v0
                di("  t (time) = L/v0 = " + r6(L) + "/" + r6(v0) + " = " + r2(tt) + " s")
            sep()
            fin = "top" if sube else "bottom"
            print("Final velocity " + ("at the " + fin + ":" if toda else "after L = " + r6(L) + " m:"))
            di("vf =", r2(vf, 3), "m/s")
            if tt is not None:
                print("Time to reach the " + fin + ":" if toda else "Time to travel L:")
                di("t =", r2(tt, 3), "s")
            if mu and toda:
                d = vf * vf / (2 * mu * G)
                print("PROCEDIMIENTO (sigue en piso, mismo mu):")
                if m:
                    di("  N (normal force) = mg = " + r6(m) + "(" + GS + ") = " + r2(m * G) + " N")
                    di("  f (friction force) = mu*N = " + r6(mu) + "(" + r6(m * G) + ") = " + r2(mu * m * G) + " N")
                di("  a (acceleration) = -f/m = -mu*g = -" + r6(mu) + "(" + GS + ") = " + r2(-mu * G) + " m/s2")
                di("  d (distance) = vf^2/(2*mu*g) = " + r6(vf) + "^2/(2(" + r6(mu) + ")(" + GS + ")) = " + r2(d) + " m")
                print("Distance before coming to a stop:")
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
    op = elige(3, None)
    if op == "1":
        m1 = num("m1 lighter mass (kg): "); m2 = num("m2 heavier mass (kg): ")
        a = (m2 - m1) * G / (m1 + m2)
        T = 2 * m1 * m2 * G / (m1 + m2)
    elif op == "2":
        m1 = num("m1 mass on the table (kg): "); m2 = num("m2 hanging mass (kg): ")
        mu = abs(num("mu friction coefficient (0 si no hay): "))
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


# ---------- 11. CONVERSIONES ----------


# ---------- 12. GRAFICAS POR TRAMOS ----------

# ---------- 13. TRABAJO Y POTENCIA ----------


# ---------- MENU PRINCIPAL ----------
ops = [("(en fis3)", None),
       ("(en fis3)", None),
       ("(en fis3)", None),
       ("(en fis3)", None),
       ("(en fis3)", None),
       ("(en fis3)", None),
       ("Caida libre", caida),
       ("Lanz vert", vertical),
       ("Proyectil", proyectil),
       ("Fuerzas piso", horizontal),
       ("Inclinado", inclinado),
       ("Poleas", poleas),
       ("(en fis2)", None),
       ("(en fis2)", None),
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
        if ops[k][1] is None:
            # version partida: ese tema va en otro programa
            print("ese tema esta en el programa")
            print(ops[k][0].strip("()").replace("en ", "") + " (abrelo aparte)")
            continue
        sep()
        try:
            ops[k][1]()
        except AlMenu:
            print("(regresaste al menu)")
        except Exception as err:
            print("Error con esos datos:", err)
            e = str(err)
            if "zero" in e:
                print("un dato no puede ser 0 (masa, mu,")
                print("tiempo, distancia...): revisalo")
            elif "domain" in e or "nonneg" in e or "range" in e:
                print("dato imposible (raiz de negativo):")
                print("revisa signos y que sobre energia")
            else:
                print("(revisa ceros, negativos o datos que faltan)")
        input("(enter para volver al menu)")


# correr el programa otra vez vuelve a abrir el menu
try:
    fisica()
finally:
    sys.modules.pop(__name__, None)
