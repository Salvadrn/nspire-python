# fis2 - Fisica 2: energia y trabajo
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


# ---------- 1. VECTORES CONCURRENTES ----------

# ---------- MRU (velocidad constante) ----------


# ---------- 2. MRUA ----------

# ---------- 3. MRUA + FRICCION (derrape) ----------

# ---------- 4. CAIDA LIBRE (abajo positivo) ----------

# ---------- 5. LANZAMIENTO VERTICAL ----------
def r6(x):
    # datos y pasos intermedios completos, sin recortar a 3 decimales
    if abs(x) < 1e-12:
        x = 0.0
    return "%.8g" % x


# ---------- 6. PROYECTILES ----------


# ---------- 7. PLANO HORIZONTAL ----------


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


# ---------- 15. EQUILIBRIO (Newton: suma de fuerzas = 0) ----------


# ---------- 8. PLANO INCLINADO ----------


# ---------- 9. POLEAS ----------

# ---------- 10. ENERGIA ----------
def en_j(x):
    # J; si es grande tambien como la maestra: 1.8x10^5
    s = r2(x, 3) + " J"
    if abs(x) >= 1e5:
        a, b = ("%.3e" % x).split("e")
        s = s + " = " + r2(float(a), 3) + "x10^" + str(int(b))
    return s

def en_res(rs):
    # resultados con el nombre de la maestra, uno por pantalla
    sep()
    for nom, s, x, u in rs:
        print(nom + ":")
        if u == "J":
            t = en_j(x)
        elif u == "km":
            t = r2(x, 3) + " m/s = " + r2(3.6 * x, 3) + " km/h"
        else:
            t = (r2(x, 4) if u == "" else r2(x, 3) + " " + u)
        di(s + " =", t)

def en_ku(m, v, h, s, lab):
    # pasos de K, U y Em de un punto (s = subindice, lab = ' at A')
    K = 0.5 * m * v * v
    U = m * G * h
    di("  K" + s + " (kinetic energy" + lab + ") = .5mv^2 = .5(" + r6(m) + ")(" + r6(v) + ")^2 = " + r2(K) + " J")
    di("  U" + s + " (potential energy" + lab + ") = mgh = " + r6(m) + "(" + GS + ")(" + r6(h) + ") = " + r2(U) + " J")
    di("  Em" + s + " (mechanical energy" + lab + ") = K + U = " + r6(K) + "+" + r6(U) + " = " + r2(K + U) + " J")
    return K, U, K + U

def en_fd(L, d):
    # fuerza de friccion promedio f = |Wf|/d (None si no dan d)
    if not d:
        print("falta d: f = |Wf|/d")
        return None
    d = abs(d)
    f = L / d
    di("  f (average friction force) = |Wf|/d = " + r6(L) + "/" + r6(d) + " = " + r2(f) + " N")
    print("Average friction force:")
    di("f =", r2(f, 3), "N")
    return f

def en_perdida():
    # energia que se llevo la friccion entre dos puntos
    tip("primero el INICIO, luego el FINAL")
    m = pos("m mass (kg): ")
    h0 = num("h0 INITIAL height (m): ")
    v0 = dato("v0 INITIAL velocity (m/s, enter = 0): ") or 0.0
    hf = dato("hf FINAL height (m, enter = 0): ") or 0.0
    vf = num("vf FINAL velocity (m/s): ")
    d = dato("d distance (m, enter si no la dan): ")
    if d is not None:
        d = abs(d)
    print("PROCEDIMIENTO:")
    K0, U0, E0 = en_ku(m, v0, h0, "0", " at the start")
    Kf, Uf, Ef = en_ku(m, vf, hf, "f", " at the end")
    L = E0 - Ef
    print("  E0 = Ef + |Ff*d|")
    di("  |Ff*d| (energy lost to friction) = E0 - Ef = " + r6(E0) + "-" + r6(Ef) + " = " + r2(L) + " J")
    en_res([("Initial mechanical energy", "Em0", E0, "J"),
            ("Final mechanical energy", "Emf", Ef, "J"),
            ("Work done by friction", "Wf", -L, "J")])
    if L < -1e-9:
        print("Emf > Em0: gano energia")
        print("(revisa los datos)")
        return
    en_fd(L, d)

def en_frenado():
    # piso horizontal con friccion, por energia: Ki = Kf + |Ff*d|
    tip("enter = no la dan / es la incognita")
    print("(km/h: escribe 72/3.6)")
    m = dato("m mass (kg, enter = no la dan): ")
    v0 = num("v0 initial velocity (m/s): ")
    d = dato("d distance (m, enter = incognita): ")
    f = dato("f friction force (N, enter si no): ")
    mu = None
    if f is None:
        mu = dato("mu kinetic friction coef. (enter si no): ")
    fr = f is not None or mu is not None
    dc = d is None
    fg = f is not None
    mg = mu is not None
    vf = None
    if d is None or not fr:
        vf = abs(dato("vf final velocity (m/s, enter = 0): ") or 0.0)
        if vf > abs(v0):
            print("vf > v0: la friccion no acelera")
            return
    if m is None and (f is not None or not fr and d is None):
        print("falta m (con f, o sin d ni mu)")
        return
    for x in (m, d, f, mu):
        if x is not None and x <= 0:
            print("m, d, f y mu deben ser > 0")
            return
    print("PROCEDIMIENTO:")
    print("  E0 = Ef + |Ff*d|:  Ki = Kf + f*d")
    if m is None:
        # m se cancela: .5v0^2 = .5vf^2 + mu*g*d
        print("  m se cancela:")
        print("  .5v0^2 = .5vf^2 + mu*g*d")
        q = "(" + rp(v0) + "^2-" + rp(vf if vf else 0.0) + "^2)"
        if vf is None:
            v2 = v0 * v0 - 2 * mu * G * d
            if v2 < 0:
                d = v0 * v0 / (2 * mu * G)
                print("se para antes de recorrer d:")
                di("  d (stopping distance) = v0^2/(2*mu*g) = " + rp(v0) + "^2/(2(" + r6(mu) + ")(" + GS + ")) = " + r2(d) + " m")
                en_res([("Stopping distance", "d", d, "m")])
                return
            vf = sqrt(v2)
            di("  vf (final velocity) = raiz(v0^2-2*mu*g*d) = raiz(" + rp(v0) + "^2-2(" + r6(mu) + ")(" + GS + ")(" + r6(d) + ")) = " + r2(vf) + " m/s")
            en_res([("Final velocity", "vf", vf, "m/s")])
        elif d is not None:
            mu = (v0 * v0 - vf * vf) / (2 * G * d)
            di("  mu (coefficient of kinetic friction) = (v0^2-vf^2)/(2gd) = " + q + "/(" + G2S + "(" + r6(d) + ")) = " + r2(mu, 4))
            en_res([("Coefficient of kinetic friction", "mu", mu, "")])
        else:
            d = (v0 * v0 - vf * vf) / (2 * mu * G)
            di("  d (" + ("stopping " if vf == 0 else "") + "distance) = (v0^2-vf^2)/(2*mu*g) = " + q + "/(2(" + r6(mu) + ")(" + GS + ")) = " + r2(d) + " m")
            en_res([("Stopping distance" if vf == 0 else "Distance", "d", d, "m")])
        return
    W = m * G
    Ki = 0.5 * m * v0 * v0
    di("  Ki (initial kinetic energy) = .5mv0^2 = .5(" + r6(m) + ")(" + r6(v0) + ")^2 = " + r2(Ki) + " J")
    if vf is not None:
        Kf = 0.5 * m * vf * vf
        di("  Kf (final kinetic energy) = .5mvf^2 = .5(" + r6(m) + ")(" + r6(vf) + ")^2 = " + r2(Kf) + " J")
    if mu is not None:
        f = mu * W
        di("  N (normal force) = mg = " + r6(m) + "(" + GS + ") = " + r2(W) + " N")
        di("  f (friction force) = mu*N = " + r6(mu) + "(" + r6(W) + ") = " + r2(f) + " N")
    rs = []
    if vf is None:
        Fd = f * d
        Kf = Ki - Fd
        di("  |Ff*d| (energy lost to friction) = f*d = " + r6(f) + "(" + r6(d) + ") = " + r2(Fd) + " J")
        di("  Kf (final kinetic energy) = Ki - |Ff*d| = " + r6(Ki) + "-" + r6(Fd) + " = " + r2(Kf) + " J")
        if Kf < 0:
            d = Ki / f
            print("Kf < 0: se para antes de d")
            di("  d (stopping distance) = Ki/f = " + r6(Ki) + "/" + r6(f) + " = " + r2(d) + " m")
            en_res([("Initial kinetic energy", "Ki", Ki, "J"),
                    ("Stopping distance", "d", d, "m")])
            return
        vf = sqrt(2 * Kf / m)
        di("  vf (final velocity) = raiz(2Kf/m) = raiz(2(" + r6(Kf) + ")/" + r6(m) + ") = " + r2(vf) + " m/s")
        rs = [("Final velocity", "vf", vf, "m/s")]
    elif d is not None:
        f = (Ki - Kf) / d
        di("  f (friction force) = (Ki-Kf)/d = (" + r6(Ki) + "-" + r6(Kf) + ")/" + r6(d) + " = " + r2(f) + " N")
    elif fr:
        d = (Ki - Kf) / f
        di("  d (" + ("stopping " if vf == 0 else "") + "distance) = (Ki-Kf)/f = (" + r6(Ki) + "-" + r6(Kf) + ")/" + r6(f) + " = " + r2(d) + " m")
    Wf = Kf - Ki
    di("  Wf (work done by friction) = Kf - Ki = " + r6(Kf) + "-" + r6(Ki) + " = " + r2(Wf) + " J")
    if mu is None and f is not None:
        mu = f / W
        di("  N (normal force) = mg = " + r6(m) + "(" + GS + ") = " + r2(W) + " N")
        di("  mu (coefficient of kinetic friction) = f/N = " + r6(f) + "/" + r6(W) + " = " + r2(mu, 4))
    rs = [("Initial kinetic energy", "Ki", Ki, "J"),
          ("Final kinetic energy", "Kf", Kf, "J"),
          ("Work done by friction", "Wf", Wf, "J")] + rs
    if f is not None and not fg:
        rs.append(("Friction force", "f", f, "N"))
    if mu is not None and not mg:
        rs.append(("Coefficient of kinetic friction", "mu", mu, ""))
    if dc and d is not None:
        rs.append(("Stopping distance" if vf == 0 else "Distance", "d", d, "m"))
    en_res(rs)
    if f is None:
        print("falta d: f = |Wf|/d")

def en_formulas():
    print("Em = K + U  (mechanical energy)")
    print("U = mgh      K = 1/2 m v^2")
    print("sin friccion: E0 = Ef")
    print("   Ki + Ui = Kf + Uf")
    print("con friccion: E0 = Ef + |Ff*d|")
    print("W neto = Kf - Ki  (W-K)")
    print("energia en joules (J) = capacity")
    print("to do work; no se crea ni se")
    print("destruye: solo se transforma")
    di("sin tiempo -> usa energia")

def energia():
    print("g = " + GS + " (menu 16 la cambia a 9.8)")
    print("1) v = raiz(2gh)")
    print("2) cuesta con friccion f (= la 5)")
    print("3) energia perdida (Em0 vs Emf)")
    print("4) pista SIN friccion (A, B, C)")
    print("5) pista CON friccion f (A, B, C)")
    print("6) rampa + piso con mu: d al parar")
    print("7) K, U y Em de un punto")
    print("8) frenado en piso (f, mu, d, vf)")
    print("9) formulas")
    op = elige(9)
    if op == "4" or op == "5":
        en_puntos(op == "5")
    elif op == "2":
        print("con L y angulo: hA = Lsin(ang)")
        en_puntos(True)
    elif op == "3":
        en_perdida()
    elif op == "6":
        en_rampa_piso()
    elif op == "7":
        en_punto()
    elif op == "8":
        en_frenado()
    elif op == "9":
        en_formulas()
    elif op == "1":
        h = num("h height (m): ")
        if h < 0:
            print("h debe ser >= 0")
            return
        v = sqrt(2 * G * h)
        print("PROCEDIMIENTO:  U=K -> mgh=.5mv^2")
        di("  v (velocity) = raiz(2gh) = raiz(" + G2S + "(" + r6(h) + ")) = " + r2(v) + " m/s")
        print("Velocity after dropping h:")
        di("v =", r2(v, 3), "m/s")
    else:
        print("Opcion no valida")

def en_puntos(con_f):
    # pista con puntos A, B, C...: Em se conserva, o cada tramo pierde
    # |Ff*d| (EmA = EmB + |Ff*d|); f en blanco = incognita
    if con_f:
        tip("EmA = EmB + |Ff*d|  (d del tramo)")
    else:
        tip("sin friccion Em es igual en todos")
    print("(cm: 800/100  g: 250/1000  km/h: /3.6)")
    m = pos("m mass (kg): ")
    hA = num("hA height at point A (m): ")
    vA = dato("vA velocity at A (m/s, enter = 0 si la sueltan): ")
    if vA is None:
        vA = 0.0
    f = 0.0
    if con_f:
        f = dato("f friction force (N, enter = incognita): ")
    n = int(num("cuantos puntos despues de A? "))
    if m <= 0:
        print("m debe ser > 0")
        return
    print("PROCEDIMIENTO:")
    KA, UA, E = en_ku(m, vA, hA, "A", " at A")
    en_res([("Potential energy at A", "UA", UA, "J"),
            ("Kinetic energy at A", "KA", KA, "J"),
            ("Mechanical energy at A", "EmA", E, "J")])
    hmax = hA
    pmax = "A"
    prev = "A"
    for i in range(min(n, 8)):
        P = "BCDEFGHI"[i]
        tr = prev + " to " + P
        at = " at " + P
        if f is None:
            # friccion incognita: se necesitan h y v en los dos extremos
            d = dato("d distance " + tr + " (m, enter si no la dan): ")
            h = num("h" + P + " height" + at + " (m): ")
            v = num("v" + P + " velocity" + at + " (m/s): ")
            print("PROCEDIMIENTO " + P + ":")
            K, U, E2 = en_ku(m, v, h, P, at)
            L = E - E2
            print("  Em" + prev + " = Em" + P + " + |Ff*d|")
            di("  |Ff*d| (energy lost to friction " + tr + ") = Em" + prev + " - Em" + P + " = " + r6(E) + "-" + r6(E2) + " = " + r2(L) + " J")
            en_res([("Mechanical energy" + at, "Em" + P, E2, "J"),
                    ("Work done by friction " + tr, "Wf", -L, "J")])
            if L < -1e-9:
                print("Em sube: no es friccion (revisa)")
            else:
                f = en_fd(L, d)
            E = E2
        else:
            Fd = 0.0
            if con_f:
                d = num("d distance " + tr + " (m): ")
                Fd = abs(f * d)
            h = dato("h" + P + " height" + at + " (m, enter si no la dan): ")
            v = None
            if h is None:
                v = dato("v" + P + " velocity" + at + " (m/s, enter si no la dan): ")
            print("PROCEDIMIENTO " + P + ":")
            if con_f:
                di("  |Ff*d| (energy lost to friction " + tr + ") = " + r6(f) + "(" + r6(d) + ") = " + r2(Fd) + " J")
                print("  Em" + prev + " = Em" + P + " + |Ff*d|")
                di("  Em" + P + " (mechanical energy" + at + ") = Em" + prev + " - |Ff*d| = " + r6(E) + "-" + r6(Fd) + " = " + r2(E - Fd) + " J")
                E = E - Fd
            else:
                print("  Em" + P + " = EmA = " + r2(E) + " J (se conserva)")
            rs = [("Mechanical energy" + at, "Em" + P, E, "J")]
            if con_f:
                rs.append(("Work done by friction " + tr, "Wf", -Fd, "J"))
            if h is None and v is None:
                en_res(rs)
                if E < 0:
                    print("Em < 0: no llega a " + P)
                    return
                print("falta v" + P + " o h" + P + ": sin eso no")
                print("salen K, U ni v en " + P)
                hz = E / (m * G)
                print("SUPONIENDO v" + P + " = 0 (se para):")
                print("  h = Em/(mg) = " + r6(E) + "/(" + r6(m) + "(" + GS + "))")
                if hz >= hmax - 1e-6:
                    print("OJO: no queda abajo de h" + pmax + " = " + r2(hmax))
                    print("si " + P + " esta mas abajo, falta v" + P)
                di("h" + P + " =", r2(hz, 3), "m (solo si v" + P + " = 0)")
                prev = P
                continue
            if h is not None:
                U = m * G * h
                K = E - U
                di("  U" + P + " (potential energy" + at + ") = mgh = " + r6(m) + "(" + GS + ")(" + r6(h) + ") = " + r2(U) + " J")
                if K < -1e-9:
                    print("No llega a " + P + ": le falta")
                    print("energia (Em " + r2(E) + " < U " + r2(U) + ")")
                    return
                K = max(K, 0.0)
                v = sqrt(2 * K / m)
                di("  K" + P + " (kinetic energy" + at + ") = Em - U = " + r6(E) + "-" + r6(U) + " = " + r2(K) + " J")
                di("  v" + P + " (velocity" + at + ") = raiz(2K/m) = raiz(2(" + r6(K) + ")/" + r6(m) + ") = " + r2(v) + " m/s")
            else:
                K = 0.5 * m * v * v
                U = E - K
                h = U / (m * G)
                di("  K" + P + " (kinetic energy" + at + ") = .5mv^2 = .5(" + r6(m) + ")(" + r6(v) + ")^2 = " + r2(K) + " J")
                di("  h" + P + " (height" + at + ") = (Em - K)/(mg) = (" + r6(E) + "-" + r6(K) + ")/(" + r6(m) + "(" + GS + ")) = " + r2(h) + " m")
            en_res([("Velocity at point " + P, "v" + P, v, "m/s"),
                    ("Height at point " + P, "h" + P, h, "m"),
                    ("Kinetic energy" + at, "K" + P, K, "J"),
                    ("Potential energy" + at, "U" + P, U, "J")] + rs)
        if h > hmax:
            hmax = h
            pmax = P
        prev = P

def en_rampa_piso():
    # baja la rampa con friccion y sigue en el piso hasta parar:
    # E0 = Ef + |Wf rampa| + |Wf piso|; sin masa, m se cancela
    tip("rampa: Wf = mu*mg*cos(ang)*L, L = h/sin")
    m = dato("m mass (kg, enter = no la dan): ")
    sm = m is None
    if sm:
        m = 1.0
    h = dato("h height of the ramp (m, enter = te dan L): ")
    L = None
    if h is None:
        L = num("L length of the ramp (m): ")
    th = num("ramp angle with the horizontal (degrees): ")
    mu1 = num("mu on the ramp (0 si no hay): ")
    mu2 = dato("mu on the floor (enter = el mismo): ")
    if mu2 is None:
        mu2 = mu1
    v0 = dato("v0 initial velocity (m/s, enter = 0 si la sueltan): ")
    if v0 is None:
        v0 = 0.0
    s_ = sin(radians(th))
    if not 0 < th <= 90 or m <= 0 or mu1 < 0 or mu2 < 0:
        print("angulo entre 0 y 90; m > 0;")
        print("mu sin signo (positiva)")
        return
    a_ = "(" + r6(th) + ")"
    print("PROCEDIMIENTO:")
    if L is None:
        L = h / s_
        di("  L (length of the ramp) = h/sin" + a_ + " = " + r6(h) + "/sin" + a_ + " = " + r2(L) + " m")
    else:
        h = L * s_
        di("  h (height of the ramp) = L*sin" + a_ + " = " + r6(L) + "sin" + a_ + " = " + r2(h) + " m")
    W = m * G
    N1 = W * cos(radians(th))
    f1 = mu1 * N1
    Wf1 = -f1 * L
    E0 = 0.5 * m * v0 * v0 + W * h
    K = E0 + Wf1
    if not sm:
        di("  N (normal force on the ramp) = mg*cos" + a_ + " = " + r6(W) + "cos" + a_ + " = " + r2(N1) + " N")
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
    if sm:
        print("  m se cancela:")
        print("  gh" + (" + .5v0^2" if v0 else "") + " = mu*g*cos*L + .5v^2")
        z = rp(v0) + "^2+" if v0 else ""
        di("  v (velocity at the bottom) = raiz(" + ("v0^2+" if v0 else "") + "2g(h-mu*cos(ang)*L)) = raiz(" + z + G2S + "(" + r6(h) + "-" + r6(mu1) + "cos" + a_ + "(" + r6(L) + "))) = " + r2(vb) + " m/s")
    else:
        print("  E0 = Ef + |Wf|:  K = Em0 - |Wf|")
        di("  K (kinetic energy at the bottom) = Em0 - |Wf| = " + r6(E0) + "-" + r6(-Wf1) + " = " + r2(K) + " J")
        di("  v (velocity at the bottom) = raiz(2K/m) = raiz(2(" + r6(K) + ")/" + r6(m) + ") = " + r2(vb) + " m/s")
    sep()
    print("Velocity at the bottom of the ramp:")
    di("v =", r2(vb, 3), "m/s")
    if not sm:
        print("Work done by friction on the ramp:")
        di("Wf =", r2(Wf1, 3), "J")
    if mu2 <= 0:
        print("Sin friccion en el piso no se para")
        return
    f2 = mu2 * W
    d = K / f2
    print("PROCEDIMIENTO (piso):")
    if sm:
        print("  .5v^2 = mu*g*d  (Kf = 0)")
        di("  d (distance on the floor) = v^2/(2*mu*g) = " + r6(vb) + "^2/(2(" + r6(mu2) + ")(" + GS + ")) = " + r2(d) + " m")
    else:
        di("  N (normal force on the floor) = mg = " + r2(W) + " N")
        di("  f (friction force on the floor) = mu*N = " + r6(mu2) + "(" + r6(W) + ") = " + r2(f2) + " N")
        print("  K = Kf + |Ff*d|, Kf = 0 (se para)")
        di("  d (distance on the floor) = K/f = " + r6(K) + "/" + r6(f2) + " = " + r2(d) + " m")
    if v0 == 0 and mu1 == mu2:
        print("  (atajo: d = h/mu - h/tan(ang))")
    sep()
    print("Distance on the horizontal surface")
    print("before stopping:")
    di("d =", r2(d, 3), "m")
    if not sm:
        print("Work done by friction on the floor:")
        di("Wf =", r2(-K, 3), "J")

def en_punto():
    # K, U y Em de un punto; lo que no den sale de los otros
    m = num("m mass (kg): ")
    print("(km/h: escribe 180/3.6)")
    v = dato("v velocity (m/s, enter si no la dan): ")
    K = None
    if v is None:
        K = dato("K kinetic energy (J, enter si no): ")
    h = dato("h height (m, enter si no la dan): ")
    U = None
    if h is None:
        U = dato("U potential energy (J, enter si no): ")
    fk = v is None and K is None
    fu = h is None and U is None
    E = None
    if fk or fu:
        E = dato("Em mechanical energy (J, enter si no): ")
    if m <= 0 or fk and fu or (fk or fu) and E is None:
        print("faltan datos: v o K, h o U")
        print("(o Em), y m > 0")
        return
    print("PROCEDIMIENTO:")
    if v is not None:
        K = 0.5 * m * v * v
        di("  K (kinetic energy) = .5mv^2 = .5(" + r6(m) + ")(" + r6(v) + ")^2 = " + r2(K) + " J")
    if h is not None:
        U = m * G * h
        di("  U (potential energy) = mgh = " + r6(m) + "(" + GS + ")(" + r6(h) + ") = " + r2(U) + " J")
    if fk:
        K = E - U
        di("  K (kinetic energy) = Em - U = " + r6(E) + "-" + r6(U) + " = " + r2(K) + " J")
    if fu:
        U = E - K
        di("  U (potential energy) = Em - K = " + r6(E) + "-" + r6(K) + " = " + r2(U) + " J")
    if K < 0:
        print("K < 0: revisa los datos")
        return
    if v is None:
        v = sqrt(2 * K / m)
        di("  v (velocity) = raiz(2K/m) = raiz(2(" + r6(K) + ")/" + r6(m) + ") = " + r2(v) + " m/s")
    rs = []
    if h is None:
        h = U / (m * G)
        di("  h (height) = U/(mg) = " + r6(U) + "/(" + r6(m) + "(" + GS + ")) = " + r2(h) + " m")
        rs = [("Height", "h", h, "m")]
    if E is None:
        E = K + U
        di("  Em (mechanical energy) = K + U = " + r6(K) + "+" + r6(U) + " = " + r2(E) + " J")
    en_res([("Kinetic energy", "K", K, "J"),
            ("Potential energy", "U", U, "J"),
            ("Mechanical energy", "Em", E, "J"),
            ("Velocity", "v", v, "km")] + rs)

# ---------- 11. CONVERSIONES ----------


# ---------- 12. GRAFICAS POR TRAMOS ----------

# ---------- 13. TRABAJO Y POTENCIA ----------
def tr_paso(t, f, s, x, u):
    # paso '  t (nombre) = formula = sustitucion = resultado unidad'
    di("  " + t + " = " + f + " = " + s + " = " + r2(x) + (" " + u if u else ""))

def tr_p(x):
    # dato completo; negativo entre parentesis: (-38.52)
    s = r6(x)
    return "(" + s + ")" if s[:1] == "-" else s

def tr_ex(ts):
    # [(signo, texto), ...] -> 'a-b+c' (se salta los de signo 0)
    s = ""
    for k, t in ts:
        if k:
            s = s + ("-" if k < 0 else "+") + t
    if s[:1] == "+":
        s = s[1:]
    return s or "0"

def tr_res(nom, sim, x):
    # resultado con el nombre de la maestra (en 2 renglones si es largo)
    if len(nom) > 35:
        k = nom.rfind(" ", 0, 35)
        print(nom[:k])
        nom = nom[k + 1:]
    print(nom + ":")
    di(sim + " =", r2(x, 3), "J")

def tr_m():
    # peso Fw y como se escribe en el procedimiento (mg o Fw)
    m = dato("m mass (kg, enter = dan peso): ")
    if m is None:
        Fw = num("Fw weight (N): ")
        return Fw, "Fw*", r6(Fw)
    return m * G, "mg", r6(m) + "(" + GS + ")"

def tr_masa(opc3):
    print("te dan: 1) masa (kg)  2) peso (N)")
    if opc3:
        print("        3) ninguno (no hace falta)")
    r = elige(3)
    if r == "3" and opc3:
        return None
    if r == "2":
        Fw = pos("Fw weight (N): ")
        print("  m = Fw/g = " + r6(Fw) + "/" + GS + " = " + r2(Fw / G) + " kg")
        return Fw / G
    return pos("m mass (kg): ")

def tr_fdcos():
    tip("enter en el que NO te dan")
    F = dato("F force (N): ")
    d = dato("d distance (m): ")
    a = dato("theta (angle F to d; friction 180): ")
    n = [F, d, a].count(None)
    if n > 1:
        print("falta mas de un dato")
        return
    W = 0.0
    if n:
        W = num("W work (J): ")
    print("PROCEDIMIENTO:")
    if a is None:
        if F * d == 0 or abs(W / (F * d)) > 1 + 1e-9:
            print("|W/(F*d)| > 1: revisa los datos")
            return
        a = degrees(acos(max(-1.0, min(1.0, W / (F * d)))))
        tr_paso("theta (angle)", "acos(W/(F*d))", "acos(" + r6(W) + "/(" + r6(F) + "(" + r6(d) + ")))", a, "degrees")
        print("Angle between F and d:")
        di("theta =", r2(a, 3), "degrees")
        return
    c = "cos(" + r6(a) + ")"
    if F is None or d is None:
        k = (d if F is None else F) * cos(radians(a))
        if abs(k) < 1e-12:
            print("dato o cos = 0: no se puede")
            return
        x = W / k
        if F is None:
            tr_paso("F (force)", "W/(d*cos(theta))", r6(W) + "/(" + r6(d) + c + ")", x, "N")
            print("Force:")
            di("F =", r2(x, 3), "N")
        else:
            tr_paso("d (distance)", "W/(F*cos(theta))", r6(W) + "/(" + r6(F) + c + ")", x, "m")
            print("Distance:")
            di("d =", r2(x, 3), "m")
        return
    W = F * d * cos(radians(a))
    tr_paso("W (work)", "F*d*cos(theta)", r6(F) + "(" + r6(d) + ")" + c, W, "J")
    print("Work done by the force:")
    di("W =", r2(W, 3), "J")
    if abs(W) < 1e-9:
        print("theta = 90: F NO hace trabajo")
    elif W < 0:
        print("W < 0: F va contra el movimiento")

def tr_subir():
    # W para subir algo (contra la gravedad); h o el tiempo de caida
    Fw, fs, ss = tr_m()
    h = dato("h height (m, enter si dan t): ")
    t = None
    if h is None:
        t = num("t fall time (s): ")
        h = G * t * t / 2
    print("PROCEDIMIENTO:")
    if t is not None:
        tr_paso("h (height)", "g*t^2/2", GHS + "(" + r6(t) + ")^2", h, "m")
    W = Fw * h
    tr_paso("W (work to lift it)", fs + "h", ss + "(" + r6(h) + ")", W, "J")
    print("Work to lift it (against gravity):")
    di("W =", r2(W, 3), "J")
    print("In kilogram-meters (kg*m):")
    di("W/g = " + r6(W) + "/" + GS + " = " + r2(W / G, 3) + " kg*m")
    print("Work done by gravity (going up):")
    di("Wg = -" + fs + "h =", r2(-W, 3), "J")
    tip("si CAE: Wg = +mgh (opcion 7)")

def tr_grav():
    # W de la gravedad con signo: Wg = mg(hi - hf)
    tip("sostenerlo quieto: W = 0 J")
    Fw, fs, ss = tr_m()
    print("1) alturas hi y hf   2) cae h")
    print("3) sube h   4) pendulo (cuerda L)")
    r = elige(4)
    if r == "4":
        L = num("L rope length (m): ")
        a = num("rope angle from vertical (degrees): ")
        dh = L * (1 - cos(radians(a)))
        print("1) sube (se aleja del punto bajo)")
        print("2) baja (llega al punto bajo)")
        dif = dh if elige(2) == "2" else -dh
    elif r == "2" or r == "3":
        dif = num("h height (m): ")
        if r == "3":
            dif = -dif
    else:
        hi = num("hi initial height (m): ")
        hf = num("hf final height (m): ")
        dif = hi - hf
    Wg = Fw * dif
    print("PROCEDIMIENTO:")
    t = "Wg (work done by gravity)"
    if r == "4":
        tr_paso("dh (height change)", "L(1-cos(theta))", r6(L) + "(1-cos(" + r6(a) + "))", dh, "m")
    if r in ("2", "3", "4"):
        sg = "" if dif >= 0 else "-"
        tr_paso(t, sg + fs + "h", sg + ss + "(" + r6(abs(dif)) + ")", Wg, "J")
    else:
        tr_paso(t, fs + "(hi-hf)", ss + "(" + r6(hi) + "-" + tr_p(hf) + ")", Wg, "J")
    print("Work done by gravity (weight):")
    di("Wg =", r2(Wg, 3), "J")
    if dif > 0:
        print("Si cae a v constante (Wnet = 0):")
        print("Work done by air resistance:")
        di("Wair = -Wg =", r2(-Wg, 3), "J")

def tr_camino():
    # friccion por un camino de tramos (el camino SI importa)
    tip("diagonal: sqrt(3^2+1^2)")
    Ff = dato("Ff friction force (N, enter = mu): ")
    mu = None
    if Ff is not None:
        Ff = abs(Ff)
    if Ff is None:
        mu = abs(num("mu k kinetic friction coefficient: "))
        N = dato("N normal force (N, enter si N = mg): ")
        if N is None:
            N = tr_m()[0]
        Ff = mu * N
    s = 0.0
    ts = ""
    k = 1
    while k < 13:
        x = dato("d" + str(k) + " segment (m, enter = fin): ")
        if x is None:
            break
        s = s + abs(x)
        ts = ts + "+" + r6(abs(x))
        print("  path = " + r2(s) + " m -> Wf = " + r2(-Ff * s) + " J")
        k = k + 1
    print("PROCEDIMIENTO:")
    if mu is not None:
        tr_paso("Ff (friction force)", "mu*N", r6(mu) + "(" + r6(N) + ")", Ff, "N")
    tr_paso("WFf (work done by friction)", "-Ff(d1+d2+...)", "-" + r6(Ff) + "(" + (ts[1:] or "0") + ")", -Ff * s, "J")
    print("Work done by friction (path):")
    di("WFf =", r2(-Ff * s, 3), "J")
    print("Work done against friction:")
    di("W =", r2(Ff * s, 3), "J")

def tr_suma():
    # W total = suma de varios trabajos (arrastrar + subir, etc.)
    tip("ej: arrastrar y luego subir")
    tot = 0.0
    ts = ""
    k = 1
    while k < 10:
        print("W" + str(k) + ": 1) F*d*cos  2) subir (mgh)")
        print("    3) ya lo tengo  enter) total")
        r = elige(3, "")
        n = "W" + str(k) + " (work " + str(k) + ")"
        if r == "1":
            F = num("F force (N): ")
            d = num("d distance (m): ")
            a = num("theta (angle F to d, degrees): ")
            w = F * d * cos(radians(a))
            tr_paso(n, "F*d*cos(theta)", r6(F) + "(" + r6(d) + ")cos(" + r6(a) + ")", w, "J")
        elif r == "2":
            Fw, fs, ss = tr_m()
            h = num("h height (m): ")
            w = Fw * h
            tr_paso(n, fs + "h", ss + "(" + r6(h) + ")", w, "J")
        elif r == "3":
            w = num("W work (J): ")
        else:
            break
        tot = tot + w
        ts = ts + "+" + tr_p(w)
        k = k + 1
    if k == 1:
        return
    print("PROCEDIMIENTO:")
    di("  Wtotal (total work) = " + ts[1:] + " = " + r2(tot) + " J")
    print("Total work done:")
    di("Wtotal =", r2(tot, 3), "J")

def tr_fcv(ram, dirm, sF, sN, phi, mu, fd, Fwx, Fwy):
    # F para velocidad constante: Sum F (a lo largo de d) = 0
    c = cos(radians(phi))
    s = sin(radians(phi))
    gx = dirm if ram else 0
    p = "cos(" + r6(phi) + ")"
    q = "sin(" + r6(phi) + ")"
    e = 0
    if fd is None:
        e = mu * sN * (1 if phi else 0)
        a = tr_ex([(gx, "Fwx"), (mu, "mu*" + ("Fwy" if ram else "Fw"))])
        b = tr_ex([(gx, r6(Fwx)), (mu, r6(mu) + "(" + r6(Fwy) + ")")])
        nu = gx * Fwx + mu * Fwy
    else:
        a = tr_ex([(1, "Ff"), (gx, "Fwx")])
        b = tr_ex([(1, r6(fd)), (gx, r6(Fwx))])
        nu = fd + gx * Fwx
    de = dirm * sF * c + e * s
    if abs(de) < 1e-12 or nu / de < 0:
        print("no puede ir a v constante")
        return None
    F = nu / de
    print("  v constant: Sum F (along d) = 0")
    tr_paso("F (applied force)", "(" + a + ")/(" + tr_ex([(dirm * sF, p), (e, "mu*" + q)]) + ")", "(" + b + ")/(" + tr_ex([(dirm * sF, p), (e, r6(mu or 0) + q)]) + ")", F, "N")
    return F

def tr_fuerzas(th, m, dirm, F, phi, sF, sN, mu, fd, d, h):
    # W de cada fuerza (th = 0: piso). F None = no la dan (v constante);
    # dirm +1 sube; sF +1 F rampa arriba; sN +1 F se separa (jala),
    # -1 aprieta (empuja). (mu, fd) como los regresa pedir_mu_f.
    ram = th != 0
    gx = dirm if ram else 0
    if ram:
        xl, yl, wl = "Fpar (F along the ramp)", "Fper (F perpendicular to the ramp)", "Fwy"
    else:
        xl, yl, wl = "Fx (horizontal part of F)", "Fy (vertical part of F)", "Fw"
    Fw = Fwx = Fwy = 0.0
    if m is not None:
        Fw = m * G
        Fwx = Fw * sin(radians(th))
        Fwy = Fw * cos(radians(th))
        tr_paso("Fw (weight)", "mg", r6(m) + "(" + GS + ")", Fw, "N")
        if ram:
            p = "sin(" + r6(th) + ")"
            tr_paso("Fwx (weight along the ramp)", "Fw*" + p, r6(Fw) + p, Fwx, "N")
            p = "cos(" + r6(th) + ")"
            tr_paso("Fwy (weight into the ramp)", "Fw*" + p, r6(Fw) + p, Fwy, "N")
    elif mu:
        print("falta la masa (para N y Ff = mu*N)")
        return
    cv = F is None or (mu is None and fd is None)
    if F is None:
        F = tr_fcv(ram, dirm, sF, sN, phi, mu, fd, Fwx, Fwy)
        if F is None:
            return
    c = cos(radians(phi))
    Fpar = F * c
    Fper = F * sin(radians(phi))
    x0 = xl.split(" ")[0]
    y0 = yl.split(" ")[0]
    if F and phi:
        p = "cos(" + r6(phi) + ")"
        tr_paso(xl, "F*" + p, r6(F) + p, Fpar, "N")
        p = "sin(" + r6(phi) + ")"
        tr_paso(yl, "F*" + p, r6(F) + p, Fper, "N")
    N = 0.0
    if m is not None:
        N = Fwy - sN * Fper
        if F and phi:
            print("  Sum Fy = 0:  N " + ("+ " if sN > 0 else "- ") + y0 + " - " + wl + " = 0")
            tr_paso("N (normal force)", wl + (" - " if sN > 0 else " + ") + y0, r6(Fwy) + ("-" if sN > 0 else "+") + r6(Fper), N, "N")
        else:
            di("  N (normal force) = " + wl + " = " + r2(N) + " N")
        if N < 0:
            print("Ojo: N < 0: F lo despega; sin")
            print("contacto no hay friccion (N = 0)")
            N = 0.0
    if mu is None and fd is None:
        k = sF * dirm * (1 if F else 0)
        Ff = k * Fpar - gx * Fwx
        print("  v constant: Sum F (along d) = 0")
        tr_paso("Ff (kinetic friction force)", tr_ex([(k, x0), (-gx, "Fwx")]), tr_ex([(k, r6(Fpar)), (-gx, r6(Fwx))]), Ff, "N")
        if Ff < 0:
            print("no puede ir a v constante")
            return
        if N > 0:
            tr_paso("mu k (kinetic coefficient)", "Ff/N" + (" = tan(" + r6(th) + ")" if ram and not F else ""), r6(Ff) + "/" + r6(N), Ff / N, "")
    elif fd is None:
        Ff = mu * N
        if mu:
            tr_paso("Ff (friction force)", "mu*N", r6(mu) + "(" + r6(N) + ")", Ff, "N")
    else:
        Ff = fd
    WF = sF * dirm * Fpar * d
    Wf = -Ff * d
    Wg = -gx * Fw * h
    Wn = WF + Wf + Wg
    if abs(Wn) < 1e-9 * max(1.0, abs(WF), abs(Wf), abs(Wg)):
        Wn = 0.0
    an = phi if sF * dirm > 0 else 180 - phi
    p = "cos(" + r6(an) + ")"
    t = "WFext (work by Fext)"
    if F:
        tr_paso(t, "F*d*" + p, r6(F) + "(" + r6(d) + ")" + p, WF, "J")
    if Ff:
        tr_paso("WFf (work by friction)", "Ff*d*cos(180)", "-" + r6(Ff) + "(" + r6(d) + ")", Wf, "J")
    print("  WN = N*d*cos(90) = 0 J")
    if ram:
        sg = "-" if dirm > 0 else ""
        tr_paso("WFw (work by the weight)", sg + "Fw*h", sg + r6(Fw) + "(" + r6(h) + ")", Wg, "J")
    else:
        print("  WFw = Fw*d*cos(90) = 0 J")
    k = 1 if F else 0
    j = 1 if Ff else 0
    i = 1 if ram else 0
    tr_paso("Wnet (net work)", tr_ex([(k, "WFext"), (j, "WFf"), (i, "WFw")]), tr_ex([(k, tr_p(WF)), (j, tr_p(Wf)), (i, tr_p(Wg))]), Wn, "J")
    sep()
    if F:
        tr_res("Work done by the applied force (Fext)", "WFext", WF)
    if Ff:
        tr_res("Work done by friction (Ff)", "WFf", Wf)
    tr_res("Work done by the normal force", "WN", 0.0)
    tr_res("Work done by the weight (Fw)", "WFw", Wg)
    tr_res("Net work (total work)", "Wnet", Wn)
    s = [[], [], ["N"]]
    for nm, w in (("Fext", WF), ("Ff", Wf), ("Fw", Wg)):
        if nm == "Fw" or (F if nm == "Fext" else Ff):
            s[0 if w > 1e-9 else (1 if w < -1e-9 else 2)].append(nm)
    print("Positive work: " + (", ".join(s[0]) or "-"))
    print("Negative work: " + (", ".join(s[1]) or "-"))
    di("No work: " + ", ".join(s[2]))
    if cv:
        di("v constante: Wnet = 0 (Kf = Ki)")
        return
    if F and mu and not ram:
        print("At constant velocity (a = 0):")
        di("Wnet = 0 J  (Kf = Ki)")
        print("ver la F y los W a v constante?")
        print("1) si   2) no (enter)")
        Fc = None
        if elige(2, "") == "1":
            print("PROCEDIMIENTO (velocidad constante):")
            Fc = tr_fcv(ram, dirm, sF, sN, phi, mu, fd, Fwx, Fwy)
        if Fc is not None:
            Nc = Fwy - sN * Fc * sin(radians(phi))
            tr_paso(t, "F*d*" + p, r6(Fc) + "(" + r6(d) + ")" + p, Fc * c * d, "J")
            tr_paso("WFf (work by friction)", "-mu*N*d", "-" + r6(mu) + "(" + r6(Nc) + ")(" + r6(d) + ")", -mu * Nc * d, "J")
    if m is not None:
        w_vf(m, Wn, d)

def trabajo():
    tip("W = F*d*cos(theta)")
    print("1)W=F*d*cos (W, F, d o angulo)")
    print("2)Wnet=Kf-Ki     3)subir: W=mgh")
    print("4)potencia       5)PISO c/fuerza")
    print("6)RAMPA c/fuerza 7)W gravedad/pend")
    print("8)W friccion camino  9)suma de W")
    op = elige(9)
    if op == "1":
        tr_fdcos()
    elif op == "2":
        tip("Wnet = Kf - Ki")
        m = num("m mass (kg): ")
        v0 = num("v0 initial velocity (m/s): ")
        vf = num("vf final velocity (m/s): ")
        Ki = 0.5 * m * v0 * v0
        Kf = 0.5 * m * vf * vf
        print("PROCEDIMIENTO:")
        tr_paso("Ki (initial kinetic energy)", ".5*m*v0^2", ".5(" + r6(m) + ")(" + r6(v0) + ")^2", Ki, "J")
        tr_paso("Kf (final kinetic energy)", ".5*m*vf^2", ".5(" + r6(m) + ")(" + r6(vf) + ")^2", Kf, "J")
        tr_paso("Wnet (net work)", "Kf - Ki", r6(Kf) + "-" + tr_p(Ki), Kf - Ki, "J")
        print("Net work:")
        di("Wnet =", r2(Kf - Ki, 3), "J")
    elif op == "3":
        tr_subir()
    elif op == "4":
        print("  1) con W y t   2) con F y v")
        s = elige(2)
        if s == "2":
            F = num("F force (N): ")
            v = num("v velocity (m/s): ")
            P = F * v
            tr_paso("P (power)", "F*v", r6(F) + "(" + r6(v) + ")", P, "W")
        else:
            W = num("W work (J): ")
            t = num("t time (s): ")
            if t == 0:
                print("t no puede ser 0")
                return
            P = W / t
            tr_paso("P (power)", "W/t", r6(W) + "/" + tr_p(t), P, "W")
        print("Power:")
        print("P =", r2(P, 3), "W")
        di("  =", r2(P / 745.7, 4), "hp")
    elif op == "5":
        trabajo_piso()
    elif op == "6":
        trabajo_rampa()
    elif op == "7":
        tr_grav()
    elif op == "8":
        tr_camino()
    elif op == "9":
        tr_suma()

def pedir_mu_f(fdesc=False):
    # (mu, None) si dan mu; (None, f) si dan la fuerza de friccion;
    # (0, None) sin friccion; (None, None) = velocidad constante (Ff
    # sale de Sum F = 0). Si F no la dan (fdesc), v cte necesita mu.
    print("friccion: 1) me dan mu  2) me dan f")
    print("          3) no hay friccion")
    print("          4) velocidad constante")
    fk = elige(4)
    if fk == "2":
        return None, abs(num("Ff friction force (N): "))
    if fk == "3":
        return 0.0, None
    if fk == "4" and not fdesc:
        return None, None
    return abs(num("mu k kinetic friction coefficient: ")), None

def w_vf(m, Wn, d=None):
    # teorema trabajo-energia: Wnet = Kf - Ki
    v0 = dato("v0 initial velocity (m/s, enter si no piden vf): ")
    if v0 is None:
        return
    print("PROCEDIMIENTO: Wnet = Kf - Ki")
    if d:
        # la v en OTRO punto (ej. a 1.5 m de los 2 m): con fuerzas
        # constantes el trabajo neto crece parejo con la distancia
        x = dato("d donde piden la v (m, enter = los " + r6(d) + " m): ")
        if x is not None and x > 0 and x != d:
            tr_paso("Wnet (net work in " + r6(x) + " m)", "Wnet*" + r6(x) + "/" + r6(d), r6(Wn) + "(" + r6(x) + ")/" + r6(d), Wn * x / d, "J")
            Wn = Wn * x / d
            d = x
    v2 = v0 * v0 + 2 * Wn / m
    if v2 < 0:
        print("vf^2 < 0: se frena antes de esa d")
        return
    vf = sqrt(v2)
    tr_paso("vf (final velocity)", "sqrt(v0^2 + 2Wnet/m)", "sqrt(" + tr_p(v0) + "^2+2(" + r6(Wn) + ")/" + r6(m) + ")", vf, "m/s")
    print("Velocity after " + r6(d) + " m:" if d else "Final velocity (work-energy):")
    di("vf =", r2(vf, 3), "m/s")

def trabajo_piso():
    tip("W de N y peso = 0 (a 90)")
    m = tr_masa(True)
    print("1) F jala (ang. ARRIBA horizontal)")
    print("2) F empuja (ang. ABAJO horizontal)")
    print("3) no hay F (se desliza solo)")
    k = elige(3)
    F = 0.0
    a_ = 0.0
    if k != "3":
        F = dato("F force (N, enter si no la dan): ")
        if F != 0:
            a_ = num("angle of F with the horizontal (degrees, 0 si horizontal): ")
    mu, fd = pedir_mu_f(F is None)
    d = num("d distance (m): ")
    dcl_piso(k == "2", F != 0, a_ if k != "3" else None)
    print("PROCEDIMIENTO:")
    tr_fuerzas(0.0, m, 1.0, F, a_, 1.0, -1.0 if k == "2" else 1.0, mu, fd, d, 0.0)

def trabajo_rampa():
    tip("subiendo Wg = -mgh; WN = 0")
    th = num("ramp angle with the horizontal (degrees): ")
    if not 0 < th < 90:
        print("el angulo de la rampa: entre 0 y 90")
        return
    m = tr_masa(False)
    print("el cuerpo: 1) sube  2) baja")
    dirm = -1.0 if elige(2) == "2" else 1.0
    print("hay fuerza aplicada F? 1) si  2) no")
    conF = elige(2) != "2"
    F = 0.0
    phi = 0.0
    sF = 1.0      # +1: F apunta rampa arriba
    sN = 1.0      # +1: F se separa de la rampa (alivia N)
    al = None
    if conF:
        F = dato("F force (N, enter si no la dan): ")
        print("F apunta: 1) rampa ARRIBA 2) ABAJO")
        print("  3) ARRIBA, angulo desde HORIZONTAL")
        r = elige(3)
        if r == "3":
            tip("si la figura lo mide desde la rampa: 1)")
            al = num("F angle above horizontal (degrees): ")
            phi = al - th
            if phi < 0:
                sN = -1.0
                phi = -phi
        else:
            sF = -1.0 if r == "2" else 1.0
            phi = num("angle of F with the ramp (degrees, 0 si paralela): ")
            if phi != 0:
                print("F: 1) se separa de la rampa (jala)")
                print("   2) aprieta la rampa (empuja)")
                sN = -1.0 if elige(2) == "2" else 1.0
    mu, fd = pedir_mu_f(F is None)
    print("te dan: 1) d (lo que recorre)")
    print("        2) h altura (d = h/sin)")
    print("        3) L base horiz (d = L/cos)")
    print("  (cm: 1200/100   mm: 17000/1000)")
    r = elige(3)
    sn = sin(radians(th))
    t = "d (distance along the ramp)"
    s = "sin(" + r6(th) + ")"
    if r == "2":
        h = num("h height (m): ")
        d = h / sn
    elif r == "3":
        L = num("L horizontal base (m): ")
        d = L / cos(radians(th))
        h = d * sn
    else:
        d = num("d distance along the ramp (m): ")
        h = d * sn
    print("PROCEDIMIENTO:")
    if al is not None:
        tr_paso("phi (angle of F with the ramp)", "alpha - theta", r6(al) + "-" + r6(th), al - th, "degrees")
    if r == "2":
        tr_paso(t, "h/" + s, r6(h) + "/" + s, d, "m")
    else:
        if r == "3":
            tr_paso(t, "L/cos(" + r6(th) + ")", r6(L) + "/cos(" + r6(th) + ")", d, "m")
        tr_paso("h (height)", "d*" + s, r6(d) + s, h, "m")
    tr_fuerzas(th, m, dirm, F, phi, sF, sN, mu, fd, d, h)

# ---------- MENU PRINCIPAL ----------
ops = [("(en fis3)", None),
       ("(en fis3)", None),
       ("(en fis3)", None),
       ("(en fis3)", None),
       ("(en fis3)", None),
       ("(en fis3)", None),
       ("(en fis1)", None),
       ("(en fis1)", None),
       ("(en fis1)", None),
       ("(en fis1)", None),
       ("(en fis1)", None),
       ("(en fis1)", None),
       ("Energia", energia),
       ("Trabajo/Potencia", trabajo),
       ("(en fis1)", None),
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
