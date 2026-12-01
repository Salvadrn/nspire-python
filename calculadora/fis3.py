# fis3 - Fisica 3: unidades, vectores, graficas, MRU, MRUA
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

# ---------- 5. LANZAMIENTO VERTICAL ----------
def r6(x):
    # datos y pasos intermedios completos, sin recortar a 3 decimales
    if abs(x) < 1e-12:
        x = 0.0
    return "%.8g" % x


# ---------- 6. PROYECTILES ----------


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


# ---------- 7. PLANO HORIZONTAL ----------


# ---------- 15. EQUILIBRIO (Newton: suma de fuerzas = 0) ----------


# ---------- 8. PLANO INCLINADO ----------


# ---------- 9. POLEAS ----------

# ---------- 10. ENERGIA ----------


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


# ---------- MENU PRINCIPAL ----------
ops = [("Unidades", conversiones),
       ("Vectores", vectores),
       ("Graficas", graficas),
       ("MRU", mru),
       ("MRUA", mrua),
       ("Derrape", derrape),
       ("(en fis1)", None),
       ("(en fis1)", None),
       ("(en fis1)", None),
       ("(en fis1)", None),
       ("(en fis1)", None),
       ("(en fis1)", None),
       ("(en fis2)", None),
       ("(en fis2)", None),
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
