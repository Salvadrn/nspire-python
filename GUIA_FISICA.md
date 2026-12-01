# Guia FISICA v10

Que opcion del menu usar para cada tipo de problema y que teclear.

**Ahora son 3 programas.** La v10 completa reinicio la calculadora al correrla (pesaba el doble que la v9.1). Partida en tres, cada parte es mas chica que la v9.1. Las partes no se han probado en la calculadora real.

- `fis1`: caida libre, lanzamiento vertical, proyectil, fuerzas en el piso, rampa, poleas, equilibrio (menus 7-12 y 15; Last practice 1-5)
- `fis2`: energia y trabajo (menus 13 y 14; Last practice 6-10)
- `fis3`: unidades, vectores, graficas, MRU, MRUA, derrape (menus 1-6)

Los numeros del menu son los mismos en los tres.

## Prueba de 2 minutos en la calculadora

1. Abre fis2 (el más chico). Debe decir «FISICA v10 (g = 9.81)» y mostrar el menú; los temas que van en otro programa salen como «(en fis1)».
2. En fis2 haz el problema 10 de abajo. Las preguntas largas deben salir en su renglón y tú contestas después de «>». Resultado: d = 20.0 m.
3. En cualquier dato teclea q. Debe decir «(regresaste al menu)».
4. Abre fis1 y haz el problema 3. Resultado: a = 2.868 m/s2.

No uses `fisica` completa ni `general`: son las grandes.

## Reglas para teclear

- `q` en cualquier dato o submenú te regresa al menú principal.
- `Enter` en un dato significa «no me lo dan». En las pausas [enter] solo avanza.
- `1,200` se lee como mil doscientos. Los decimales van con punto: 2.5
- `72/3.6` para pasar km/h a m/s. Centímetros a metros: 1200/100.
- `12/sin(20)` puedes teclear cuentas con sin, cos, tan (en grados) y sqrt.
- `16` cambia g. Arranca en 9.81; las láminas de Newton y Energía dicen 9.8.

## Que menu usar

| Menu | Tipo de problema |
|---|---|
| 1 (fis3) | Convertir unidades, prefijos, notación científica (11 = cualquier unidad (in, ft, mi, lb, km/h…)) |
| 2 (fis3) | Vectores: componentes, resultante, dirección |
| 3 (fis3) | Gráficas x-t y v-t |
| 4 (fis3) | Velocidad constante, distancia y desplazamiento, rapidez media |
| 5 (fis3) | Acelera o frena (v0, vf, a, t, x) (si frena, la a va negativa) |
| 6 (fis3) | Derrape: frena con fricción |
| 7 (fis1) | Se suelta o cae |
| 8 (fis1) | Se lanza hacia arriba |
| 9 (fis1) | Proyectil: horizontal o con ángulo |
| 10 (fis1) | Caja en el piso con fuerza; elevador (1 = caja, 2 = elevador) |
| 11 (fis1) | Rampa: normal, aceleración, velocidad, tiempo, y sigue en el piso |
| 12 (fis1) | Poleas |
| 13 (fis2) | Energía: pistas A-B-C, rampa + piso, K, U y Em, frenado (4 sin fricción, 5 con fricción, 6 rampa + piso, 7 un punto, 8 frenado) |
| 14 (fis2) | Trabajo de cada fuerza y trabajo neto; potencia (5 piso, 6 rampa, 1 W = F·d·cos, 7 gravedad, 4 potencia) |
| 15 (fis1) | Cuerdas y tensiones (equilibrio) |
| 16 (los 3) | Cambiar g entre 9.81 y 9.8 |

## Last practice, tecla por tecla

Resultados con g = 9.81. `Enter` = dato que no te dan.

### 1. Tiro horizontal (en fis1)

Pelota lanzada horizontal desde un edificio de 25 m a 8.25 m/s.

Teclas: `9` (Proyectil) → `2` (horizontal) → `8.25` (v0) → `25` (h, la altura) → `Enter` (R (no la dan)) → `1` (MAS: x, y, v en un tiempo t) → `1.5` (t) → `0` (listo)

- a) Time to hit the ground: t = 2.258 s
- b) Distance from the building: R = 18.625 m
- c) Final velocity, horizontal axis: vx = 8.25 m/s
- d) Final velocity, vertical axis: vfy = 22.147 m/s (hacia abajo)
- e) Resultant velocity at impact: vf = 23.634 m/s
- f) En t = 1.5 s: |v| = 16.87 m/s
- g) En t = 1.5 s: x = 12.375 m, y = -11.036 m (13.964 m sobre el piso)

### 2. Tiro con ángulo (en fis1)

Golfista: 30 m/s a 35° sobre la horizontal.

Teclas: `9` (Proyectil) → `1` (con ángulo) → `30` (v0) → `35` (ángulo) → `Enter` (altura de salida (sale del piso)) → `1` (MAS: x, y, v en un tiempo t) → `1.5` (t) → `1` (otra vez) → `0.5` (t) → `0` (listo)

- a) Maximum height: hmax = 15.091 m
- b) Time in the air: t = 3.508 s
- c) Horizontal distance: R = 86.21 m
- d) Resultant velocity at impact: vf = 30.0 m/s, 35° bajo la horizontal
- e) En t = 1.5 s: |v| = 24.701 m/s
- f) En t = 0.5 s: x = 12.287 m, y = 7.377 m

### 3. Caja jalada en el piso (en fis1)

Caja de 20 kg, cuerda a 30°, F = 100 N, μk = 0.2.

Teclas: `10` (Fuerzas piso) → `1` (caja jalada/empujada) → `1` (piden la aceleración) → `1` (te dan la masa) → `20` (m) → `1` (F jala (ángulo arriba)) → `30` (ángulo de F) → `100` (F) → `0.2` (mu k)

- a) Sale el diagrama de cuerpo libre
- N = 146.2 N, f = 29.24 N
- b) Acceleration: a = 2.868 m/s2

### 4. Carro en la rampa (en fis1)

Carro de 1500 kg, rampa de 20°, μk = 0.10, largo 80 m, parte del reposo.

Teclas: `11` (Inclinado) → `20` (ángulo de la rampa) → `1` (te dan la masa) → `1500` (m) → `1` (baja solo) → `1` (me dan mu) → `0.10` (mu k) → `Enter` (v0 (parte del reposo)) → `80` (L, largo de la rampa) → `Enter` (L es toda la rampa) → `Enter` (t (no lo dan))

- a) Sale el diagrama de cuerpo libre
- b) Normal force: N = 13827.577 N
- c) Acceleration: a = 2.433 m/s2
- d) Final velocity at the bottom: vf = 19.732 m/s
- e) Tiempo al fondo: t = 8.109 s
- f) Distancia en el piso antes de detenerse: d = 198.441 m

Ojo: En «fricción» teclea primero la opción 1 y después 0.10. Si tecleas 0.10 donde va la opción, ahora te lo rechaza y vuelve a preguntar.

### 5. Bloque jalado rampa arriba (en fis1)

Bloque de 10 kg, plano de 40°, F = 125 N a 30° de la superficie, μk = 0.20.

Teclas: `11` (Inclinado) → `40` (ángulo de la rampa) → `1` (te dan la masa) → `10` (m) → `2` (lo jalan con una F) → `1` (F apunta rampa ARRIBA) → `30` (ángulo de F con la rampa) → `1` (F se separa de la rampa (jala)) → `1` (el cuerpo sube) → `1` (piden la aceleración) → `125` (F) → `1` (me dan mu) → `0.20` (mu k) → `Enter` (v0) → `Enter` (L) → `Enter` (t)

- Fuerza normal: N = 12.649 N
- Aceleración: a = 4.267 m/s2 (rampa arriba)

### 6. Trabajo: caja en el piso (en fis2)

Niño jala caja de 10 kg con 25 N a 30°, μk = 0.15, 3 m.

Teclas: `14` (Trabajo) → `5` (PISO: W de cada fuerza) → `1` (te dan la masa) → `10` (m) → `1` (F jala) → `25` (F) → `30` (ángulo) → `1` (me dan mu) → `0.15` (mu k) → `3` (d) → `Enter` (ver F a v constante: no) → `Enter` (v0 (no piden vf))

- a) Work done by the child: WFext = 64.952 J
- b) Work done by friction: WFf = -38.52 J
- c) Net work: Wnet = 26.432 J
- d) A velocidad constante: Wnet = 0 J

### 7. Trabajo: baúl en la rampa (en fis2)

650 N a 30° sobre la rampa de 20°, baúl de 45 kg, μ = 0.75, altura 1200 cm.

Teclas: `14` (Trabajo) → `6` (RAMPA: W de cada fuerza) → `20` (ángulo de la rampa) → `1` (te dan la masa) → `45` (m) → `1` (el cuerpo sube) → `1` (sí hay fuerza F) → `650` (F) → `1` (F rampa ARRIBA) → `30` (ángulo de F con la rampa) → `1` (F se separa (jala)) → `1` (me dan mu) → `0.75` (mu k) → `2` (te dan la altura h) → `1200/100` (h en metros) → `Enter` (v0)

- Work done by the man: WFext = 19750.293 J
- Work done by friction: WFf = -2363.737 J
- (extra) Work done by the weight: WFw = -5297.4 J, Wnet = 12089.156 J

Ojo: La altura va en metros: 1200 cm se teclea 1200/100.

### 8. Energía: pista sin fricción (en fis2)

Partícula de 5.00 kg se suelta en A (5.00 m); B está a 3.20 m.

Teclas: `13` (Energía) → `4` (pista SIN fricción) → `5` (m) → `5` (hA) → `Enter` (vA (la sueltan)) → `2` (puntos después de A) → `3.2` (hB) → `Enter` (hC (no la dan)) → `Enter` (vC (no la dan))

- a) Velocity at B: vB = 5.943 m/s
- b) Mechanical energy at C: EmC = 245.25 J (la misma que en A)

### 9. Energía: pista con fricción (en fis2)

15 kg, pasa por A (5.00 m) a 5.0 m/s, fricción 30 N, A→B 5 m, B→C 1 m, B a 3.20 m.

Teclas: `13` (Energía) → `5` (pista CON fricción f) → `15` (m) → `5` (hA) → `5` (vA) → `30` (f) → `2` (puntos después de A) → `5` (d de A a B) → `3.2` (hB) → `1` (d de B a C) → `Enter` (hC (es lo que piden)) → `Enter` (vC (no la dan))

- a) Speed at B: vB = 6.349 m/s
- Mechanical energy at C: EmC = 743.25 J
- b) Height at C: falta la velocidad en C para sacarla

Ojo: A este problema le falta un dato: sin la velocidad en C no hay una sola altura. Si te dan vC, tecléala en el último paso y sale hC. Si dicen que se detiene en C, el programa da hC = 5.051 m y lo marca como suposición.

### 10. Energía: rampa y piso (en fis2)

2 kg, h = 5 m, rampa de 45°, μ = 0.2 en rampa y piso.

Teclas: `13` (Energía) → `6` (rampa + piso con mu) → `2` (m) → `5` (h) → `45` (ángulo) → `0.2` (mu en la rampa) → `Enter` (mu en el piso (el mismo)) → `Enter` (v0 (la sueltan))

- Velocity at the bottom: v = 8.859 m/s
- Distance on the horizontal before stopping: d = 20.0 m
