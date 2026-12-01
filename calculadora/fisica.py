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

def un_dir(x, y, s):
    # direccion como la maestra: tan^-1, cuadrante y 'N of E';
    # regresa (angulo estandar, texto)
    if x == 0 or y == 0:
        k = (0 if x > 0 else 180) if y == 0 else (90 if y > 0 else 270)
        t = ("East", "North", "West", "South")[k // 90] + " (" + str(k) + " deg)"
        di("  on an axis: " + t)
        return k, t
    th = degrees(atan(abs(y) / abs(x)))
    q = (0 if y > 0 else 3) if x > 0 else (1 if y > 0 else 2)
    a = (th, 180 - th, 180 + th, 360 - th)[q]
    t = r2(th, 2) + " deg " + ("N" if y > 0 else "S") + " of " + ("E" if x > 0 else "W")
    di("  theta (reference angle) = tan^-1(|" + s + "y|/|" + s + "x|) = tan^-1("
       + r2(abs(y)) + "/" + r2(abs(x)) + ") = " + r2(th, 2) + " deg")
    di("  Quadrant " + ("I", "II", "III", "IV")[q] + ": " + t)
    if q:
        di("  angle = " + ("", "180 - ", "180 + ", "360 - ")[q] + r2(th, 2)
           + " = " + r2(a, 2) + " deg")
    return a, t + " (" + r2(a, 2) + " deg)"

def un_otros():
    print("1) Vx, Vy -> V y theta\n2) arco: semicirculo, 1/4...\n"
          "(alberca n vueltas: D = 2nL, x = 0)")
    if un_op(2) == "1":
        x = num("Vx (con signo): ")
        y = num("Vy (con signo): ")
        V = sqrt(x * x + y * y)
        print("PROCEDURE:")
        di("  V (magnitude) = sqrt(Vx^2 + Vy^2) = sqrt(" + rp(x) + "^2 + "
           + rp(y) + "^2) = " + r2(V))
        t = "none (V = 0)"
        if V:
            a, t = un_dir(x, y, "V")
        print("Magnitude:")
        di("V =", r2(V, 3))
        print("Direction:")
        di(t)
        return
    d = num("diametro d: ")
    f = num("fraccion de vuelta (1/2): ")
    D = f * pi * d
    x = abs(d * sin(radians(180 * f)))
    print("PROCEDURE:")
    di("  D (distance) = fraction x pi x d = " + r6(f) + " x pi x " + r2(d) + " = " + r2(D))
    di("  x (displacement) = chord = d sin(180 x fraction) = " + r2(x))
    print("Distance:")
    di("D =", r2(D, 3))
    print("Displacement (semicircle = d):")
    di("x =", r2(x, 3))

def un_dig(x):
    # cifras significativas de x (para escoger el factor mas limpio)
    m = ("%.12g" % abs(x)).split("e")[0]
    return len(m.replace(".", "").strip("0"))

def un_sci(x, sig=10):
    # 7.2e+06 -> '7.2 x 10^6'
    m, n = (("%." + str(sig - 1) + "e") % x).split("e")
    if "." in m:
        m = m.rstrip("0").rstrip(".")
    return m + " x 10^" + str(int(n))

def un_dec(x, sig=6):
    # todas las cifras, sin 'e': 1,080,000 y 0.0000672
    m, n = (("%." + str(sig - 1) + "e") % x).split("e")
    d = m.lstrip("-").replace(".", "").rstrip("0") or "0"
    k = int(n) + 1
    s = "-" if x < 0 else ""
    if k <= 0:
        return s + "0." + "0" * -k + d
    r = d + "0" * (k - len(d)) if k >= len(d) else d[:k] + "." + d[k:]
    e = r.split(".")[0]
    g = r[len(e):]
    while len(e) > 3:
        g = "," + e[-3:] + g
        e = e[:-3]
    return s + e + g

def un_n(x):
    # numero corto para los pasos: 2.54, 3600, 10^6, 7.2 x 10^9
    s = "%.12g" % x
    if "e" in s or abs(x) >= 1e7 or (abs(x) >= 1e5 and un_dig(x) == 1):
        s = un_sci(x, 12)
        if s[:5] == "1 x 1":
            s = s[4:]
    return s

def un_fac(u, f, w, g, e, sd):
    # factor de conversion '(1000 m / 1 km)': 1 u = f/g w; en el
    # denominador va volteado; ^e para area y volumen
    r = f / g
    if un_dig(r) < un_dig(1 / r) or (un_dig(r) == un_dig(1 / r) and r >= 1):
        a, b = un_n(r) + " " + w, "1 " + u
    else:
        a, b = "1 " + w, un_n(1 / r) + " " + u
    if sd < 0:
        a, b = b, a
    return "  x (" + a + " / " + b + ")" + ("^" + str(e) if e > 1 else "")

def un_atomo(t):
    # 'km' -> (factor SI, (L, M, T, otra), unidad SI) o None
    if t.lower() in UN_AL and t not in UN_T and t not in UNI \
            and not (t[:1] in PRE and t[1:] in UN_P):
        t = UN_AL[t.lower()]
    if t not in UN_T and len(t) > 1 and t.lower() in UN_T:
        t = t.lower()
    if t in UN_T:
        x = UN_T[t]
        return x[0], x[2:] + ("",), x[1]
    if t in UNI:
        return 1.0, (0, 0, 0, t), t
    for r in (t[:2], t[:1]):
        q = t[len(r):]
        r = "k" if r == "K" else r
        if r in PRE and r != "1" and q in UN_P:
            x = UN_T[q]
            return PRE[r] * x[0], x[2:] + ("",), x[1]
        if r in PRE and r != "1" and q in UNI:
            return PRE[r], (0, 0, 0, q), q
    return None

def un_unid(s):
    # 'ft3/s' -> [(u, f, dim, exp, +1 arriba / -1 abajo, unidad SI)]
    s = s.replace(" ", "").replace("**", "").replace("^", "").replace("\u00b5", "u")
    out = []
    sd = 1
    for parte in s.split("/")[:2]:
        for t in parte.split("*"):
            e = 1
            if len(t) > 1 and t[-1] in "23":
                e = int(t[-1])
                t = t[:-1]
            x = un_atomo(t)
            if x is None:
                return None
            out.append((t, x[0], x[1], e, sd, x[2]))
        sd = -1
    return out

def un_dim(us):
    # exponentes totales (L, M, T y otras) para ver si se pueden convertir
    L = [0, 0, 0]
    o = {}
    for (u, f, d, e, sd, lab) in us:
        for i in range(3):
            L[i] += d[i] * e * sd
        if d[3]:
            o[d[3]] = o.get(d[3], 0) + e * sd
    return L, sorted([k for k in o.items() if k[1]])

def un_conv(v, a, b, sig=6):
    # convierte v [a] a [b] con la cadena de factores de conversion
    fa = un_unid(a)
    fb = un_unid(b)
    if not fa or not fb or un_dim(fa) != un_dim(fb):
        print(a + " -> " + b + ": no se puede\n(miden cosas distintas)")
        return
    F = 1.0
    for x in fa:
        F = F * x[1] ** (x[3] * x[4])
    for x in fb:
        F = F / x[1] ** (x[3] * x[4])
    r = v * F
    print("PROCEDURE (conversion factors):")
    m, n = ("%e" % F).split("e")
    n = int(n)
    if len(fa) == 1 == len(fb) and fa[0][5] == fb[0][5] and m == "1.000000" and n:
        print("  " + a + " -> " + b + ": point " + str(abs(n)) + " places "
              + ("RIGHT" if n > 0 else "LEFT"))
    print("  " + un_n(v) + " " + a)
    usa = [0] * len(fb)
    for (u, f, d, e, sd, lab) in fa:
        j = -1
        for k in range(len(fb)):
            w, g = fb[k][0], fb[k][1]
            # directo si el factor es limpio (2.54, 12, 1000); si no, por SI
            if not usa[k] and fb[k][2:5] == (d, e, sd) and (w == u or min(
                    un_dig(f / g), un_dig(g / f)) < 5 and 1e-3 <= f / g <= 1e4):
                j = k
                break
        if j < 0:
            if f != 1 or u != lab:
                print(un_fac(u, f, lab, 1.0, e, sd))
        else:
            usa[j] = 1
            if fb[j][0] != u:
                print(un_fac(u, f, fb[j][0], fb[j][1], e, sd))
    for k in range(len(fb)):
        w, g, d, e, sd, lab = fb[k]
        if not usa[k] and (g != 1 or w != lab):
            print(un_fac(lab, 1.0, w, g, e, sd))
    print("  = " + un_dec(r, sig) + " " + b)
    q = fb[0][0]
    n = ""
    if len(fb) == 1:
        n = nombre_completo("", q) if q in UNOM else nombre_completo(q[0].replace("K", "k"), q[1:]) if q[1:] in UNOM else ""
        if n:
            n = "(" + ("", "", "square ", "cubic ")[fb[0][3]] + n[1:]
    print("Answer: " + n)
    di(un_n(v) + " " + a + " = " + un_dec(r, sig) + " " + b)
    if r and (abs(r) >= 1e4 or abs(r) < 0.01):
        di("  = " + un_sci(r, sig) + " " + b)

def un_nc(x):
    # numero en notacion cientifica y en decimal, con el paso del punto
    n = int(un_sci(x).split("^")[1]) if x else 0
    w = ("LEFT", "RIGHT")
    print("PROCEDURE:\n  decimal -> sci: the point moves\n  " + str(abs(n))
          + " places " + w[n < 0] + ", exponent " + "%+d" % n
          + "\n  (sci -> decimal: " + w[n > 0] + ")\nScientific notation:")
    di("  " + un_sci(x))
    print("Decimal form:")
    di("  " + un_dec(x, 10))

def un_pu(msg):
    # pide una unidad hasta que se entienda (q = menu)
    while True:
        a = un_lee(msg)
        if un_unid(a):
            return a
        print("unidad no valida (q = menu). Vale:")
        print("m km cm mm in ft yd mi g kg lb oz")
        print("s min h L mL gal N J W, km/h, m2")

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
def vectores():
    tip("angulo desde +x (E=0 N=90 O=180 S=270) o rumbo N30E")
    tip("0 = otros: Vx,Vy -> V | arco")
    n = int(num("Cuantos vectores (0=otros)? "))
    if n < 1:
        un_otros()
        return
    tab = []
    rx = ry = D = 0.0
    for i in range(n):
        print("Vector", i + 1)
        m = num("  magnitude (N o m): ")
        a = pedir_angulo("  angulo en grados: ")
        x = m * cos(radians(a))
        y = m * sin(radians(a))
        # sin residuos tipo 6e-17 (cos 90): ejes exactos
        if abs(x) < 1e-9 * abs(m):
            x = 0.0
        if abs(y) < 1e-9 * abs(m):
            y = 0.0
        tab.append((i + 1, m, a, x, y))
        rx = rx + x
        ry = ry + y
        D = D + abs(m)
    if abs(rx) < 1e-9 * D:
        rx = 0.0
    if abs(ry) < 1e-9 * D:
        ry = 0.0
    sep()
    print("TABLA DE COMPONENTES\n  #   mag    ang     x       y")
    for (i, m, a, x, y) in tab:
        print(" ", i, " ", r2(m, 2), " ", r2(a, 1), " ",
              r2(x, 2), " ", r2(y, 2))
    print("  SUMA          ", r2(rx, 2), " ", r2(ry, 2))
    sep()
    print("PROCEDURE:")
    for (i, m, a, x, y) in tab:
        k = "  V" + str(i)
        if x == 0 or y == 0:
            # sobre un eje: E/N +, O/S -
            di(k + " on an axis: V" + ("x = " + r2(x) if y == 0 else "y = " + r2(y)))
        else:
            for c, f, w in (("x", " cos", x), ("y", " sin", y)):
                di(k + c + " (" + c + " component) = V" + str(i) + f + "(theta) = "
                   + r2(m) + f + "(" + r6(a) + ") = " + r2(w))
    if n > 1:
        for c, j, w in (("x", 3, rx), ("y", 4, ry)):
            di("  R" + c + " (sum of V" + c + ") = "
               + " + ".join([rp(q[j]) for q in tab]) + " = " + r2(w))
    R = sqrt(rx * rx + ry * ry)
    di("  R (resultant) = sqrt(Rx^2 + Ry^2) = sqrt(" + rp(rx) + "^2 + "
       + rp(ry) + "^2) = " + r2(R))
    t = "none (R = 0)"
    if R:
        a, t = un_dir(rx, ry, "R")
    if n > 1:
        di("  D (distance) = " + " + ".join([r2(abs(q[1])) for q in tab]) + " = " + r2(D))
    sep()
    print("Resultant (displacement):")
    di("R =", r2(R, 3), "(units of the data)")
    print("Direction:")
    di(t)
    if R:
        print("Equilibrant (cancels R):")
        di(r2(R, 3), "at", r2((a + 180) % 360, 2), "deg")
    print("Distance (if displacements):")
    di("D =", r2(D, 3))
    s = dato("t total (Enter = no hay): ")
    if s is None:
        return
    if s <= 0:
        print("t debe ser > 0")
        return
    print("PROCEDURE:")
    di("  v (speed) = D/t = " + r2(D) + "/" + r6(s) + " = " + r2(D / s))
    di("  v (velocity) = R/t = " + r2(R) + "/" + r6(s) + " = " + r2(R / s))
    print("Speed (units of D/t):")
    di("v =", r2(D / s, 3))
    print("Velocity (direction of R):")
    di("v =", r2(R / s, 3))

# ---------- MRU (velocidad constante) ----------
def ci_n(x):
    # 3x10^8 en vez de 300000000.0 (numeros enormes o diminutos)
    if x == 0 or 1e-3 <= abs(x) < 1e6:
        return r2(x)
    m, e = ("%.3e" % x).split("e")
    if "." in m:
        m = m.rstrip("0").rstrip(".")
    return m + "x10^" + str(int(e))

def ci_f(x):
    # dato completo en los pasos (0.3125, no 0.313); 10.0 queda 10.0
    if x != 0 and not 1e-3 <= abs(x) < 1e6:
        return ci_n(x)
    s = r2(x)
    return s if abs(float(s) - x) < 1e-9 * (1 + abs(x)) else r6(x)

def ci_p(x):
    s = ci_f(x)
    return "(" + s + ")" if s[:1] == "-" else s

def ci_s(x):
    # con signo: +4.0 / -1.9
    return ("+" if x > 0 else "") + r2(x)

def ci_u(km):
    # unidades: (distancia, tiempo, velocidad)
    return ("km", "h", "km/h") if km else ("m", "s", "m/s")

def ci_kmh(v, km):
    # la otra unidad de una velocidad: m/s <-> km/h
    return ci_n(v / 3.6 if km else v * 3.6) + (" m/s" if km else " km/h")

def ci_r(nom, paso):
    # resultado: el nombre de la maestra y el paso con numeros
    print(nom + ":")
    di("  " + paso)

def ci_despl():
    print("1) tramos (N S E W, up, down)")
    print("2) arco de circulo (semicircle)")
    print("3) vueltas ida y vuelta (laps)")
    op = elige(3)
    if op == "2":
        d = num("d diameter of the circle (m): ")
        fr = fraccion("fraction of the circle (1/2, 1/4, 1): ")
        ci_r("Distance traveled", "d (distance) = fraction*pi*diameter = " + ci_f(fr) + "(pi)(" + ci_f(d) + ") = " + r2(fr * pi * d) + " m")
        ci_r("Displacement", "x (displacement) = chord = " + ("diameter" if fr == 0.5 else "d*sin(" + r6(fr * 180) + ")") + " = " + r2(abs(d * sin(fr * pi))) + " m")
        return
    if op == "3":
        L = num("L length of the pool (m): ")
        n = num("n laps (ida y vuelta): ")
        k = int(round(2 * n)) % 2
        ci_r("Total distance", "d (distance) = 2*n*L = 2(" + ci_f(n) + ")(" + ci_f(L) + ") = " + r2(2 * n * L) + " m")
        ci_r("Displacement", "x (displacement) = " + r2(L * k) + " m " + ("(at the far end)" if k else "(back at the start)"))
        return
    print("unidad: 1) m  2) km  3) mm")
    un = {"2": "km", "3": "mm"}.get(elige(3), "m")
    PAL = ("East", "West", "North", "South", "up", "down", "positive", "negative")
    print("dir: E W N S, U(up) D(down), + -")
    print("(enter en el leg = ya no hay)")
    L = []
    W = [0, 2]
    while len(L) < 20:
        m = dato("leg " + str(len(L) + 1) + " (" + un + "): ")
        if m is None:
            break
        k = -1
        while k < 0:
            s = input("dir> ").strip().upper()
            if es_salir(s):
                raise AlMenu()
            k = "EWNSUD+-O".find(s) if len(s) == 1 else -1
            if k < 0:
                print("no valida (E, W, N, S, U, D, +, -)")
        k = 1 if k == 8 else k
        e = 1 if 2 <= k <= 5 else 0
        W[e] = k - k % 2
        L.append((abs(m), e, 1 - 2 * (k % 2)))
    if not L:
        return
    rx = ry = D = 0.0
    ej = []
    for (m, e, g) in L:
        D += m
        if e:
            ry += m * g
        else:
            rx += m * g
        if e not in ej:
            ej.append(e)
    f = {"km": 1000.0, "mm": 0.001}.get(un, 1.0)
    cv = lambda z: "" if f == 1 else " = " + ci_n(z * f) + " m"
    ci_r("Distance", "d (distance) = " + " + ".join([ci_f(z[0]) for z in L]) + " = " + r2(D) + " " + un + cv(D))
    lin = len(ej) == 1
    if lin:
        X = rx + ry
        w = W[ej[0]]
        w = PAL[w] if X > 0 else PAL[w + 1] if X < 0 else "back at the start"
        ci_r("Displacement", "xy"[ej[0]] + " (displacement) = " + " + ".join(["(" + ci_s(z[0] * z[2]) + ")" for z in L]) + " = " + ci_s(X) + " " + un + cv(X) + " (" + w + ")")
    else:
        X = sqrt(rx * rx + ry * ry)
        th = degrees(atan2(abs(ry), abs(rx)))
        wx = PAL[W[0] + (1 if rx < 0 else 0)]
        wy = PAL[W[1] + (1 if ry < 0 else 0)]
        w = r2(th, 2) + " deg " + wy + " of " + wx
        if W[1] == 4:
            w = r2(th, 2) + " deg " + ("above" if ry > 0 else "below") + " the horizontal (" + wx + ")"
        if abs(ry) < 1e-9 or abs(rx) < 1e-9:
            w = wx if abs(ry) < 1e-9 else wy
        print("Rx =", r2(rx), un, " Ry =", r2(ry), un)
        ci_r("Displacement", "x (displacement) = sqrt(Rx^2+Ry^2) = sqrt(" + rp(rx) + "^2+" + rp(ry) + "^2) = " + r2(X) + " " + un + cv(X))
        di("  ang (direction) = atan(|Ry|/|Rx|) = atan(" + r2(abs(ry)) + "/" + r2(abs(rx)) + ") = " + w)
    t = dato("t total time (enter = no hay): ")
    if not t:
        return
    print("t en: 1) s  2) min  3) h")
    q = elige(3)
    km = un == "km"
    u = ci_u(km)
    tt = t * {"2": 60.0, "3": 3600.0}.get(q, 1.0) / (3600.0 if km else 1.0)
    if tt != t:
        print("t =", ci_f(t), {"2": "min", "3": "h"}.get(q, "s"), "=", ci_f(tt), u[1])
    if not km:
        D, X = D * f, X * f
    ci_r("Speed", "v (speed) = d/t = " + ci_f(D) + "/" + ci_p(tt) + " = " + r2(D / tt) + " " + u[2] + " = " + ci_kmh(D / tt, km))
    ci_r("Velocity", "v (velocity) = x/t = " + ci_f(X) + "/" + ci_p(tt) + " = " + (ci_s if lin else r2)(X / tt) + " " + u[2] + " = " + ci_kmh(X / tt, km) + " (" + w + ")")

def ci_tramos():
    tip("dame 2 de v, t, d; 45 min = 45/60 h")
    print("1) m, s, m/s    2) km, h, km/h")
    km = elige(2) == "2"
    u = ci_u(km)
    ds = []
    tt = []
    vs = []
    print("enter en v, t y d = ya no hay")
    while len(ds) < 20:
        print("Segment", len(ds) + 1)
        v = dato("  v speed (" + u[2] + "): ")
        t = dato("  t time (" + u[1] + "): ")
        d = dato("  d distance (" + u[0] + "): ")
        if v is None and t is None and d is None:
            break
        if d is None and v is not None and t is not None:
            d = v * t
            di("  d (distance) = v*t = " + ci_f(v) + "(" + ci_f(t) + ") = " + r2(d) + " " + u[0])
        elif t is None and v and d is not None:
            t = d / v
            di("  t (time) = d/v = " + ci_f(d) + "/" + ci_p(v) + " = " + r2(t) + " " + u[1])
        elif v is None and t and d is not None:
            v = d / t
        elif v is None or t is None or d is None:
            print("dame 2 de los 3 (v, t, d)")
            continue
        ds.append(d)
        tt.append(t)
        vs.append(v)
    D = sum(ds)
    T = sum(tt)
    if T <= 0:
        return
    sep()
    ci_r("Total distance", "d (total distance) = " + " + ".join([ci_f(z) for z in ds]) + " = " + r2(D) + " " + u[0])
    ci_r("Total time", "t (total time) = " + " + ".join([ci_f(z) for z in tt]) + " = " + r2(T) + " " + u[1])
    ci_r("Average speed for the entire trip", "v (average speed) = d/t = " + ci_f(D) + "/" + ci_p(T) + " = " + r2(D / T) + " " + u[2] + " = " + ci_kmh(D / T, km))
    pm = sum(vs) / len(vs)
    if abs(pm - D / T) > 1e-9:
        print("OJO: NO es el promedio de las v:")
        di("(" + "+".join([ci_f(z) for z in vs]) + ")/" + str(len(vs)) + " = " + r2(pm) + " MAL")

def ci_dos():
    tip("+ derecha, - izquierda; frena: a contra v0")
    P = []
    for n in "AB":
        print("Body " + n + ":")
        P.append((n, num("  x0 initial position (m): "), num("  v0 initial velocity (m/s): "),
                  num("  a acceleration (m/s2): ")))
    t = num("t time (s): ")
    sep()
    X = []
    for (n, x0, v0, a) in P:
        X.append(x0 + v0 * t + 0.5 * a * t * t)
        ci_r("Position of " + n, "x" + n + " (position of " + n + ") = x0+v0*t+.5at^2 = " + ci_f(x0) + "+" + ci_p(v0) + "(" + ci_f(t) + ")+.5(" + ci_f(a) + ")(" + ci_f(t) + ")^2 = " + r2(X[-1]) + " m (moved " + ci_s(X[-1] - x0) + " m)")
    ci_r("Separation between them", "d (separation) = |xB-xA| = |" + ci_f(X[1]) + "-" + ci_p(X[0]) + "| = " + r2(abs(X[1] - X[0])) + " m")

def ci_y(ts, ys, t):
    # valor de la grafica en t (recta entre las esquinas)
    i = 0
    while i < len(ts) - 2 and t > ts[i + 1]:
        i += 1
    return ys[i] + (ys[i + 1] - ys[i]) * (t - ts[i]) / (ts[i + 1] - ts[i])

def ci_area(t1, v1, t2, v2, ux):
    # area bajo v-t de t1 a t2: (displacement con signo, distance)
    b = t2 - t1
    if v1 * v2 < 0:
        tc = t1 - v1 * b / (v2 - v1)
        print("  v = 0 at t =", r2(tc), "(turns back)")
        A = D = 0.0
        for (b, h) in ((tc - t1, v1), (t2 - tc, v2)):
            di("  A (area) = b*h/2 = (" + ci_f(b) + ")(" + ci_f(h) + ")/2 = " + r2(b * h / 2) + " " + ux)
            A += b * h / 2
            D += abs(b * h / 2)
        return A, D
    A = b * (v1 + v2) / 2
    lo = v1 if abs(v1) < abs(v2) else v2
    if v1 == v2:
        s = "b*h = (" + ci_f(b) + ")(" + ci_f(v1) + ")"
    elif lo == 0:
        s = "b*h/2 = (" + ci_f(b) + ")(" + ci_f(v1 + v2) + ")/2"
    else:
        s = "b*h1 + b*h2/2 = (" + ci_f(b) + ")(" + ci_f(lo) + ") + (" + ci_f(b) + ")(" + ci_f(v1 + v2 - 2 * lo) + ")/2"
    di("  A (area = displacement) = " + s + " = " + r2(A) + " " + ux)
    return A, abs(A)

def ci_piezas(ts, ys, vt, u, lab):
    # tramos de la grafica: tipo y pendiente (si lab) y areas
    ux, ut, uv = u
    As = []
    Ds = []
    cl = ["", "", ""]
    for i in range(len(ts) - 1):
        t1, t2, y1, y2 = ts[i], ts[i + 1], ys[i], ys[i + 1]
        s = (y2 - y1) / (t2 - t1)
        if lab:
            k = r6(t1) + "-" + r6(t2)
            print("Segment " + k + " " + ut + ":")
            if vt:
                j = 0 if y1 == 0 and y2 == 0 else 3 if s == 0 else 4 if y1 * s >= 0 and y2 * s >= 0 else 5
            else:
                j = 0 if s == 0 else 1 if s > 0 else 2
                cl[j] = cl[j] + (", " if cl[j] else " ") + k
            print("  " + ("at rest (v = 0)", "URM, positive direction", "URM, negative direction",
                          "URM (constant velocity), a = 0", "UARM, speeding up", "UARM, slowing down")[j])
            di("  " + ("a (acceleration) = (vf-vi)" if vt else "v (velocity) = (xf-xi)") + "/(tf-ti) = (" + ci_f(y2) + "-" + ci_p(y1) + ")/(" + ci_f(t2) + "-" + ci_p(t1) + ") = " + r2(s) + " " + (uv + "2" if vt else uv))
        if vt:
            A, d = ci_area(t1, y1, t2, y2, ux)
        else:
            A = y2 - y1
            d = abs(A)
        As.append(A)
        Ds.append(d)
    for j in range(3):
        if cl[j]:
            print(("At rest:", "Positive direction:", "Negative direction:")[j] + cl[j], ut)
    X = sum(As)
    D = sum(Ds)
    sx = (" + ".join([ci_p(A) for A in As]) if len(As) > 1 else "area") if vt else "xf-xi = " + ci_f(ys[-1]) + "-" + ci_p(ys[0])
    T = ts[-1] - ts[0]
    sep()
    ci_r("Distance", "d (distance) = " + (" + ".join([ci_f(d) for d in Ds]) + " = " if len(Ds) > 1 else "") + r2(D) + " " + ux)
    ci_r("Displacement", "x (displacement) = " + sx + " = " + r2(X) + " " + ux)
    if vt:
        ci_r("Average acceleration", "a (average acceleration) = (vf-vi)/(tf-ti) = (" + ci_f(ys[-1]) + "-" + ci_p(ys[0]) + ")/(" + ci_f(ts[-1]) + "-" + ci_p(ts[0]) + ") = " + r2((ys[-1] - ys[0]) / T) + " " + uv + "2")
    ci_r("Average velocity", "v (average velocity) = x/t = " + ci_f(X) + "/" + ci_p(T) + " = " + r2(X / T) + " " + uv)
    ci_r("Average speed", "v (average speed) = d/t = " + ci_f(D) + "/" + ci_p(T) + " = " + r2(D / T) + " " + uv)

def mru():
    tip("a=0: solo x = v*t. No uses las formulas de MRUA aqui")
    print("1) v, x o t (deja VACIO lo que buscas)")
    print("2) encuentro de dos moviles")
    print("3) distance y displacement")
    print("4) average speed por tramos")
    print("5) v, x o t en km, h y km/h")
    print("6) dos moviles con a (UARM)")
    op = elige(6)
    if op == "3":
        return ci_despl()
    if op == "4":
        return ci_tramos()
    if op == "6":
        return ci_dos()
    if op in ("1", "5"):
        km = op == "5"
        u = ci_u(km)
        v = dato("v velocity (" + u[2] + "): ")
        x = dato("x distance (" + u[0] + "): ")
        t = dato("t time (" + u[1] + "): ")
        if v is None and x is not None and t:
            v = x / t
            s = "v (velocity) = x/t = " + ci_f(x) + "/" + ci_p(t) + " = " + ci_n(v) + " " + u[2]
        elif x is None and v is not None and t is not None:
            x = v * t
            s = "x (displacement) = v*t = " + ci_f(v) + "(" + ci_f(t) + ") = " + ci_n(x) + " " + u[0]
        elif t is None and v and x is not None:
            t = x / v
            s = "t (time) = x/v = " + ci_f(x) + "/" + ci_p(v) + " = " + ci_n(t) + " " + u[1]
        else:
            print("Dame 2 de los 3 (y sin ceros que dividan)")
            return
        print("PROCEDIMIENTO:")
        di("  " + s)
        sep()
        print("Average velocity (speed):")
        di("v =", ci_n(v), u[2], "=", ci_n(v / 3.6 if km else v * 3.6), "m/s" if km else "km/h")
        print("Displacement (distance):")
        di("x =", ci_n(x), u[0])
        print("Time:")
        di("t =", ci_n(t), u[1])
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
    tip("frena/decelera: a NEGATIVA. km/h: 72/3.6")
    mu = abs(num("mu friction coefficient (0 si no hay): "))
    F = dato("F applied force in N (enter si no hay): ")
    mm = dato("m mass in kg (enter si no hay): ")
    v0 = dato("v0 initial velocity (m/s): ")
    vf = dato("vf final velocity (m/s): ")
    a = dato("a acceleration (m/s2, con signo): ")
    t = dato("t time (s): ")
    x = dato("x distance (m): ")
    proc = []
    tec = (v0, vf, a, t, x)
    if a and v0 and vf is not None and a * v0 > 0 and \
            abs(vf) < abs(v0) and vf * v0 >= 0:
        # la v baja pero la a se tecleo con el signo de v0: frena
        a = -a
        print("OJO: frena (v baja de", r2(v0), "a", r2(vf) + "):")
        di("la a va CONTRA v0: uso a = " + r2(a) + " m/s2")
        proc.append("a = " + ci_f(a) + " (braking: opposite to v0)")
    if F is not None and mm is not None and mm > 0 and a is None:
        f = mu * mm * G
        a = (F - f) / mm
        proc.append("f=mu*m*g = " + r2(mu) + "(" + r2(mm) + ")(" + GS + ") = " + r2(f) + " N")
        proc.append("a=(F-f)/m = (" + r2(F) + "-" + rp(f) + ")/" + rp(mm) + " = " + r2(a))
        if a < 0 and not v0:
            sep()
            print("F = " + r2(F) + " N < friction f = " + r2(f) + " N:")
            print("desde el reposo NO se mueve")
            di("a = 0, vf = 0, x = 0")
            return
        if a < 0:
            proc.append("F < f: va frenando")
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
        for _ in range(12):
            if v0 is not None and a is not None and t is not None and vf is None:
                vf = v0 + a * t
                proc.append("vf=v0+a*t = " + ci_f(v0) + "+(" + ci_f(a) + ")(" + ci_f(t) + ") = " + r2(vf))
            elif v0 is not None and vf is not None and t and a is None:
                a = (vf - v0) / t
                proc.append("a=(vf-v0)/t = (" + ci_f(vf) + "-" + ci_p(v0) + ")/" + ci_p(t) + " = " + r2(a))
            elif v0 is not None and vf is not None and a and t is None:
                t = (vf - v0) / a
                proc.append("t=(vf-v0)/a = (" + ci_f(vf) + "-" + ci_p(v0) + ")/" + ci_p(a) + " = " + r2(t))
            elif v0 is not None and vf is not None and x and a is None:
                a = (vf * vf - v0 * v0) / (2 * x)
                proc.append("a=(vf^2-v0^2)/2x = (" + ci_p(vf) + "^2-" + ci_p(v0) + "^2)/(2(" + ci_f(x) + ")) = " + r2(a))
            elif v0 is not None and a is not None and x is not None and vf is None:
                v2 = v0 * v0 + 2 * a * x
                if abs(v2) < 1e-9 * (v0 * v0 + abs(2 * a * x) + 1):
                    v2 = 0.0
                if v2 < 0:
                    if v0 * a < 0:
                        print("No llega a x: se para antes,")
                        di("en x = " + r2(-v0 * v0 / (2 * a)) + " m (t = " + r2(-v0 / a) + " s)")
                    else:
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
                proc.append("vf=sqrt(v0^2+2ax) = sqrt(" + ci_p(v0) + "^2+2(" + ci_f(a) + ")(" + ci_f(x) + ")) = " + r2(vf))
                if vf < 0 and a != 0:
                    proc.append("(vf<0: da el menor t >= 0)")
                if otro is not None and rz > 0 and not fric:
                    # frena: llega a x ANTES de pararse (no regresa)
                    proc.append("(stops: v = 0 at t = " + r2(-v0 / a) + " s, x = " + r2(-v0 * v0 / (2 * a)) + " m)")
            elif v0 is not None and t and x is not None and a is None:
                a = 2 * (x - v0 * t) / (t * t)
                proc.append("a=2(x-v0*t)/t^2 = 2(" + ci_f(x) + "-" + ci_p(v0) + "(" + ci_f(t) + "))/" + ci_p(t) + "^2 = " + r2(a))
            elif vf is not None and a is not None and t is not None and v0 is None:
                v0 = vf - a * t
                if abs(v0) < 1e-9 * (abs(a or 0) * abs(t) + abs(vf or 0) + 1):
                    v0 = 0.0          # sale del reposo: residuo de redondeo
                proc.append("v0=vf-a*t = " + ci_f(vf) + "-(" + ci_f(a) + ")(" + ci_f(t) + ") = " + r2(v0))
            elif vf is not None and a is not None and x is not None and v0 is None:
                v2 = vf * vf - 2 * a * x
                if abs(v2) < 1e-9 * (vf * vf + abs(2 * a * x) + 1):
                    v2 = 0.0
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
                proc.append("v0=sqrt(vf^2-2ax) = sqrt(" + ci_p(vf) + "^2-2(" + ci_f(a) + ")(" + ci_f(x) + ")) = " + r2(v0))
                if a != 0 and t is None and rz > 0 and not fric \
                        and (vf + v0) / a >= -1e-12:
                    proc.append("(tambien sirve v0 = " + r2(-v0) + ")")
            elif vf is not None and t and x is not None and v0 is None:
                v0 = 2 * x / t - vf
                if abs(v0) < 1e-9 * (abs(a or 0) * abs(t) + abs(vf or 0) + 1):
                    v0 = 0.0          # sale del reposo: residuo de redondeo
                proc.append("v0=2x/t-vf = 2(" + ci_f(x) + ")/" + ci_p(t) + "-" + ci_p(vf) + " = " + r2(v0))
            elif a is not None and t and x is not None and v0 is None:
                v0 = (x - 0.5 * a * t * t) / t
                if abs(v0) < 1e-9 * (abs(a or 0) * abs(t) + abs(vf or 0) + 1):
                    v0 = 0.0          # sale del reposo: residuo de redondeo
                proc.append("v0=(x-.5at^2)/t = (" + ci_f(x) + "-.5(" + ci_f(a) + ")(" + ci_f(t) + ")^2)/" + ci_p(t) + " = " + r2(v0))
            elif x is None and v0 is not None and vf is not None and a and t_dato is None:
                x = (vf * vf - v0 * v0) / (2 * a)
                proc.append("x=(vf^2-v0^2)/2a = (" + ci_p(vf) + "^2-" + ci_p(v0) + "^2)/(2(" + ci_f(a) + ")) = " + r2(x))
            elif x is None and v0 is not None and a is not None and t is not None:
                x = v0 * t + 0.5 * a * t * t
                proc.append("x=v0*t+.5at^2 = " + ci_f(v0) + "(" + ci_f(t) + ")+.5(" + ci_f(a) + ")(" + ci_f(t) + ")^2 = " + r2(x))
            elif t is None and a == 0 and v0 and x is not None:
                t = x / v0
                proc.append("t=x/v0 (a = 0: URM) = " + ci_f(x) + "/" + ci_p(v0) + " = " + r2(t))
            else:
                break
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
    nt = len([z for z in tec if z is not None])
    if nt >= 4 and (abs(vf - (v0 + a * t)) > 0.01 * max(abs(vf), abs(v0), 1.0) or
                    abs(x - (v0 * t + 0.5 * a * t * t)) > 0.01 * max(abs(x), 1.0)):
        print("OJO: te sobran datos y NO coinciden")
        print("con v0, a, t sale x = " + r2(v0 * t + 0.5 * a * t * t) + " m")
        di("usa solo 3 datos del mismo tramo")
    elif not fric and a * v0 < 0 and tec[3] is not None and tec[1] is None \
            and t > abs(v0 / a) * (1 + 1e-9):
        print("OJO: frena y se PARA antes de ese t:")
        print("v = 0 en t = v0/|a| = " + r2(abs(v0 / a)) + " s,")
        print("x = v0^2/(2|a|) = " + r2(v0 * v0 / (2 * abs(a))) + " m.")
        print("Si ahi se queda quieto, esa es la")
        di("respuesta (abajo: si regresara).")
    elif tec[2] is not None and tec[1] is None and v0 and a * v0 > 0:
        print("(a con el signo de v0 = ACELERA;")
        print(" si FRENA repite con a NEGATIVA)")
    print("Initial velocity:")
    di("v0 =", r2(v0, 3), "m/s")
    print("Final velocity:")
    di("vf =", r2(vf, 3), "m/s")
    print("Change in velocity (increase):")
    di("dv = vf-v0 =", r2(vf - v0, 3), "m/s")
    print(("Braking a" if a * v0 < 0 else "A") + "cceleration:")
    di("a  =", r2(a, 3), "m/s2")
    print("Time:")
    di("t  =", r2(t, 3), "s")
    print("Distance traveled (displacement):")
    di("x  =", r2(x, 3), "m")

# ---------- 3. MRUA + FRICCION (derrape) ----------
def derrape():
    tip("la masa se cancela: a = mu*g siempre")
    print("1) v0 desde huella (mu, d)")
    print("2) distancia de alto (v0, mu)")
    op = elige(2, None)
    if op == "1":
        mu = abs(num("mu friction coefficient: ")); d = abs(num("d skid mark length (m): "))
        v0 = sqrt(2 * mu * G * d)
        print("PROCEDIMIENTO:")
        di("  a=mu*g = (" + r2(mu) + ")(" + GS + ") = " + r2(mu * G))
        di("  v0=raiz(2*mu*g*d) = raiz(2(" + r2(mu) + ")(" + GS + ")(" + r2(d) + "))")
        di("a =", r2(mu * G, 3), "m/s2 (braking acceleration)")
        di("v0 (velocity when the skid starts) =", r2(v0, 3), "m/s =", r2(v0 * 3.6, 1), "km/h")
    else:
        v0 = abs(num("v0 initial velocity (m/s): ")); mu = abs(num("mu friction coefficient: "))
        if mu == 0:
            print("mu debe ser > 0 (sin friccion no frena)")
            return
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
PRE = {"E": 1e18, "P": 1e15, "T": 1e12, "G": 1e9,
       "M": 1e6, "k": 1e3, "h": 1e2, "da": 1e1,
       "1": 1.0,
       "d": 1e-1, "c": 1e-2, "m": 1e-3, "u": 1e-6,
       "n": 1e-9, "p": 1e-12, "f": 1e-15, "a": 1e-18}

NOM = {"exa": "E", "peta": "P", "tera": "T", "giga": "G",
       "mega": "M", "kilo": "k", "hecto": "h", "deca": "da",
       "deci": "d", "centi": "c", "mili": "m", "milli": "m",
       "micro": "u", "nano": "n", "pico": "p", "femto": "f", "atto": "a"}
UNI = ("mol", "cd", "Pa", "Hz", "ohm", "m", "g", "s", "A", "L", "N", "J",
       "W", "F", "B", "V", "C")

ORDEN = ["E","P","T","G","M","k","h","da","1","d","c","m","u","n","p","f","a"]
PNOMD = {"E":"exa","P":"peta","T":"tera","G":"giga","M":"mega","k":"kilo",
         "h":"hecto","da":"deca","1":"","d":"deci","c":"centi","m":"milli",
         "u":"micro","n":"nano","p":"pico","f":"femto","a":"atto"}
# convertidor: factor EXACTO a SI, unidad SI y exponentes de (longitud,
# masa, tiempo); las de UN_P aceptan prefijo (km, mg, ms, mL)
UN_T = {"m": (1.0, "m", 1, 0, 0), "g": (0.001, "kg", 0, 1, 0),
        "s": (1.0, "s", 0, 0, 1), "L": (0.001, "m3", 3, 0, 0),
        "N": (1.0, "N", 1, 1, -2), "J": (1.0, "J", 2, 1, -2),
        "W": (1.0, "W", 2, 1, -3), "Pa": (1.0, "Pa", -1, 1, -2),
        "in": (0.0254, "m", 1, 0, 0), "ft": (0.3048, "m", 1, 0, 0),
        "yd": (0.9144, "m", 1, 0, 0), "mi": (1609.344, "m", 1, 0, 0),
        "lb": (0.45359237, "kg", 0, 1, 0), "lbs": (0.45359237, "kg", 0, 1, 0),
        "oz": (0.028349523125, "kg", 0, 1, 0),
        "gal": (0.003785411784, "m3", 3, 0, 0), "min": (60.0, "s", 0, 0, 1),
        "h": (3600.0, "s", 0, 0, 1), "mph": (0.44704, "m/s", 1, 0, -1)}
UN_T["ton"] = (907.18474, "kg", 0, 1, 0)      # short ton, como su tabla
# como escribe ella las unidades (p55): miles/h, pounds, inches, liters
UN_AL = {"miles": "mi", "mile": "mi", "inches": "in", "inch": "in",
         "feet": "ft", "foot": "ft", "yards": "yd", "pounds": "lb",
         "pound": "lb", "ounces": "oz", "gallons": "gal", "liters": "L",
         "liter": "L", "hr": "h", "hours": "h", "sec": "s", "seconds": "s",
         "minutes": "min", "ml": "mL", "meters": "m", "grams": "g"}
UN_P = ("m", "g", "s", "L", "N", "J", "W", "Pa")
UN_EXP = [1]
UNOM = {"m":"meters","g":"grams","s":"seconds","L":"liters","A":"amperes",
        "N":"newtons","J":"joules","W":"watts","Pa":"pascals",
        "mol":"moles","cd":"candelas","F":"farads","B":"bytes",
        "V":"volts","Hz":"hertz","in":"inches","ft":"feet","yd":"yards",
        "mi":"miles","lb":"pounds","oz":"ounces","gal":"gallons",
        "min":"minutes","h":"hours"}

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
    print("value with EVERY prefix:")
    for q in ORDEN:
        if q == "1":
            et = (uni if uni else "base") + " (no prefix)"
        else:
            et = q + uni
        print(" ", et, "=", un_sci(v * fac / PRE[q], 7))

ULT_UNI = [""]
ULT_SYM = ["1"]

def menu_pref():
    print("1)E   2)P  3)T    4)G  5)M  6)k")
    print("7)h   8)da 9)BASE 10)d 11)c 12)m")
    print("13)u  14)n 15)p   16)f 17)a")

def parse_pref(p):
    # '6', '0' (base), 'k', 'K', 'kilo', 'km', 'Kg', 'uF', 'um' (o con mu),
    # 'TB', 'cm2' (el 2 o 3 final queda en UN_EXP); K = kilo como la maestra
    p = p.strip().replace("\u00b5", "u").replace("\u03bc", "u")
    UN_EXP[0] = 1
    if len(p) > 1 and p[-1] in "23" and not p[0].isdigit():
        UN_EXP[0] = int(p[-1])
        p = p[:-1].rstrip("^*")
    if p.isdigit():
        i = int(p)
        if i > 17:
            return None
        ULT_SYM[0] = ORDEN[i - 1] if i else "1"
        return PRE[ULT_SYM[0]]
    if p in UNI:
        ULT_UNI[0] = p
        ULT_SYM[0] = "1"
        return 1.0
    for u in ("",) + UNI:
        r = p[:len(p) - len(u)]
        r = NOM.get(r.lower(), "k" if r == "K" else r)
        if p.endswith(u) and r in PRE and r != "1":
            if u:
                ULT_UNI[0] = u
            ULT_SYM[0] = r
            return PRE[r]
    return None

def pedir_prefijo(msg):
    menu_pref()
    print("(o letras: km, Kg, uF, mL, pico)")
    while True:
        p = un_lee(msg)
        if p == "":
            ULT_SYM[0] = "1"
            UN_EXP[0] = 1
            return 1.0
        f = parse_pref(p)
        if f is not None:
            return f
        print("no valido (in ft lb h: opcion 11)")
        msg = "otra vez: "

def conversiones():
    print("1)prefijos k,m,u  2)area/vol cm2 m3\n3)km/h mi/h m/s   4)temp C<->K\n"
          "5)tiempo h min s  6)vol m3 L mL\n7)densidad        8)chuleta SI\n"
          "9)operar x10^n    10)notacion cient\n11)CUALQUIER unidad: in ft mi lb\n"
          "  oz gal yd, km/h, ft3/s, m2...")
    op = elige(11)
    if op == "1" or op == "2":
        tip("K=kilo u=micro: Kg MJ uF TB" if op == "1" else
            "1 cm2 = 10^-4 m2 (m3 tambien)")
        v = num("valor (solo el numero): ")
        ULT_UNI[0] = ""
        a = pedir_prefijo("prefijo actual: ")
        s1 = ULT_SYM[0]
        e = UN_EXP[0]
        uni = ULT_UNI[0]
        if op == "1":
            if uni == "":
                print("unidad: 1)m 2)g 3)s 4)L 5)N 6)J\n7)W 8)Pa 9)mol 10)cd\n"
                      "(o escribe A F B V Hz; Enter = m)")
                u = un_lee("> ")
                if u.isdigit() and 1 <= int(u) <= 10:
                    u = ("m", "g", "s", "L", "N", "J", "W", "Pa", "mol", "cd")[int(u) - 1]
                uni = u if u in UNI else "m"
            menu_pref()
            d = un_lee("destino (ENTER = tabla): ")
            if d.lower() == "base":
                d = "0"
            elif d == "m" and uni != "m":
                d = "12"                   # con otra unidad, m = mili
            b = parse_pref(d) if d else None
            if b is None:
                if e > 1:
                    print("area/volumen: escribe el destino")
                    print("(ej. cm2, m3) o usa la opcion 2")
                    return
                if d:
                    print("no entendi el destino; tabla:")
                tabla_completa(v, a, uni)
                return
        else:
            b = pedir_prefijo("prefijo destino: ")
            e = str(max(e, UN_EXP[0], 2))
            uni = uni or "m"
            if uni != "m":
                print("area/volumen es con metros (cm2,")
                print("m3). Para " + uni + " usa la opcion 1 u 11")
                return
        if ULT_UNI[0] and ULT_UNI[0] != uni:
            print(uni + " -> " + ULT_UNI[0] + ": no se puede")
            print("(m3, L, mL: usa la opcion 6 u 11)")
            return
        if op == "1":
            # cm2 o m3 tecleado en prefijos: es area/volumen
            e = max(e, UN_EXP[0])
            e = str(e) if e > 1 else ""
        un_conv(v, s1.replace("1", "") + uni + e, ULT_SYM[0].replace("1", "") + uni + e, 10)
    elif op == "3":
        tip("1 m/s = 3.6 km/h")
        v = num("valor (solo el numero): ")
        print("1) km/h -> m/s    2) m/s -> km/h\n3) mi/h -> m/s    4) m/s -> mi/h")
        d = int(un_op(4)) - 1
        un_conv(v, ("km/h", "m/s", "mi/h", "m/s")[d], ("m/s", "km/h", "m/s", "mi/h")[d])
    elif op == "4":
        tip("K = C + 273.15; el Kelvin no usa grados")
        v = num("valor (solo el numero): ")
        print("1) C -> K    2) K -> C")
        d = un_op(2)
        if d == "1":
            print("PROCEDURE:\n  K = C + 273.15 = " + r6(v) + " + 273.15\nTemperature:")
            di("=", r2(v + 273.15, 2), "K")
        else:
            print("PROCEDURE:\n  C = K - 273.15 = " + r6(v) + " - 273.15\nTemperature:")
            di("=", r2(v - 273.15, 2), "C")
    elif op == "5":
        tip("1 h = 60 min = 3600 s")
        v = num("valor (solo el numero): ")
        print("1) h -> s     2) min -> s\n3) s -> min y h   4) h -> min\n5) min -> h")
        d = int(un_op(5)) - 1
        if d == 2:
            print("  " + un_n(v) + " s x (1 min / 60 s)\n  " + un_n(v) + " s x (1 h / 3600 s)")
            di("=", "%.10g" % (v / 60), "min =", "%.10g" % (v / 3600), "h")
        else:
            un_conv(v, ("h", "min", "", "h", "min")[d], ("s", "s", "", "min", "h")[d])
    elif op == "6":
        tip("1 m3 = 1000 L; 1 L = 1000 mL; 1 mL = 1 cm3")
        v = num("valor (solo el numero): ")
        print("1) m3 -> L y mL   2) L -> m3 y mL\n3) mL -> L y m3")
        d = un_op(3)
        print("  " + un_n(v) + {"1": " m3 x (1000 L / 1 m3)", "2": " L x (1 m3 / 1000 L)",
                                "3": " mL x (1 L / 1000 mL)"}[d])
        if d == "1":
            di("=", "%.10g" % (v * 1000), "L =", "%.10g" % (v * 1e6), "mL")
        elif d == "2":
            di("=", "%g" % (v / 1000), "m3 =", "%g" % (v * 1000), "mL")
        else:
            di("=", "%g" % (v / 1000), "L =", "%g" % (v / 1e6), "m3")
    elif op == "7":
        tip("g/cm3 -> kg/m3: multiplica x1000 (agua = 1000)")
        v = num("valor (solo el numero): ")
        print("1) g/cm3 -> kg/m3  2) kg/m3 -> g/cm3")
        d = un_op(2) == "1"
        un_conv(v, "g/cm3" if d else "kg/m3", "kg/m3" if d else "g/cm3")
    elif op == "9":
        tip("4x10^-3 o 4e-3; x = por")
        a = num("primer numero: ")
        o = ""
        while o not in ("*", "/", "+", "-"):
            o = un_lee("operacion (* / + -): ").replace("x", "*").replace("X", "*")
        b = num("segundo numero: ")
        if o == "/" and b == 0:
            print("no se divide entre cero")
            return
        r = a * b if o == "*" else (a / b if o == "/" else (a + b if o == "+" else a - b))
        print("(" + un_sci(a) + ") " + o + " (" + un_sci(b) + ")")
        un_nc(r)
    elif op == "10":
        tip("ej: 1,430,000 o 43x10^6")
        un_nc(num("numero: "))
    elif op == "11":
        tip("km/h -> ft/s, ft3/s, m2, lb")
        v = num("valor (solo el numero): ")
        un_conv(v, un_pu("de (ej km/h, ft2): "), un_pu("a (ej ft/s, m2): "))
    elif op == "8":
        print("FUNDAMENTAL: quantity (symbol)\n length (l): meter m\n"
              " mass (m): kilogram kg\n time (t): second s\n"
              " electric current (I): ampere A\n temperature (T): kelvin K\n"
              " amount of substance (n): mole mol")
        di(" luminous intensity (Iv): candela cd")
        print("DERIVED: quantity (symbol): unit\n volume (V): m3, liter L\n"
              " density (rho): kg/m3\n velocity (v): m/s\n"
              " acceleration (a): m/s2\n force (F): newton N = kg*m/s2\n"
              " pressure (p): pascal Pa = N/m2\n work (W): joule J = N*m")
        di(" power (P): watt W = J/s")
        print("SCALARS (magnitude, no direction):\n distance, speed, mass, energy,\n"
              " density, power, length, area,\n volume, time, temperature, work\n"
              "VECTORS (magnitude and direction):\n displacement, velocity, weight,\n"
              " acceleration, force, impulse,\n pressure, momentum, gravity, drag")
        di("(asi viene en su tabla, p64)")
    else:
        print("Opcion no valida")

# ---------- 12. GRAFICAS POR TRAMOS ----------
def graficas():
    tip("x-t: pendiente = v | v-t: pendiente = a, AREA = x")
    print("1) x-t   2) v-t   (s, m, m/s)")
    print("3) x-t   4) v-t   (h, km, km/h)")
    m = elige(4)
    vt = m in ("2", "4")
    u = ci_u(m in ("3", "4"))
    et = "v" if vt else "x"
    ts = []
    ys = []
    print("esquinas; enter en t = ya no hay")
    while len(ts) < 40:
        t = dato("t" + str(len(ts) + 1) + " time (" + u[1] + "): ")
        if t is None:
            break
        if ts and t <= ts[-1]:
            print("t debe crecer (antes: " + r6(ts[-1]) + ")")
            continue
        ts.append(t)
        ys.append(num(et + str(len(ts)) + (" velocity (" + u[2] if vt else " position (" + u[0]) + "): "))
    if len(ts) < 2:
        print("necesito 2 puntos o mas")
        return
    sep()
    if vt:
        z = []
        for i in range(len(ts)):
            if ys[i] == 0:
                z.append(r6(ts[i]))
            if i and ys[i - 1] * ys[i] < 0:
                z.append(r2(ts[i] - ys[i] * (ts[i] - ts[i - 1]) / (ys[i] - ys[i - 1])))
        if z:
            print("Stopped (v = 0) at t =", ", ".join(z), u[1])
        print("Maximum speed:")
        di("v =", r2(max([abs(y) for y in ys])), u[2])
    ci_piezas(ts, ys, vt, u, True)
    while True:
        sep()
        print("MAS de la misma grafica:")
        print("1) de t1 a t2 (" + et + " en t1 y t2,")
        print("   distance, displacement...)")
        print("0) listo")
        op = elige(1, "", True)
        if op == "0":
            return
        if op != "1":
            print("opcion no valida (0 = listo)")
            continue
        sep()
        ta = num("t1 start time (" + u[1] + "): ")
        tb = num("t2 end time (" + u[1] + "): ")
        if not ts[0] <= ta < tb <= ts[-1]:
            print("t1 < t2, de", r6(ts[0]), "a", r6(ts[-1]))
            continue
        pt = [ta] + [z for z in ts if ta < z < tb] + [tb]
        py = [ci_y(ts, ys, z) for z in pt]
        print("From t = " + r6(ta) + " to " + r6(tb) + " " + u[1] + ":")
        q = " " + (u[2] if vt else u[0])
        print("  " + et + "(" + r6(ta) + ") = " + r2(py[0]) + q + " ; " + et + "(" + r6(tb) + ") = " + r2(py[-1]) + q)
        ci_piezas(pt, py, vt, u, False)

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
