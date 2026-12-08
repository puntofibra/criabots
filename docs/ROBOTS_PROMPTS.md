# CRIATURIX — Guía de robots modulares y prompts

Guía fija para rehacer piezas o **añadir razas nuevas** en el futuro.
Plantilla aprobada: `img/robots/plantilla.png` (1536×1024, sin fondo). **Adjuntarla SIEMPRE** en ChatGPT con cada prompt.


> **ACTUALIZACIÓN (8-12-2026): el primer método NO sirvió.** Las piezas dibujadas por separado no encajaban (cuerno fuera de su hueco, cola saliendo de otro sitio con el hueco vacío, antenas sueltas, bocas como un pegote). Método nuevo: **KIT** = robot montado + despiece exacto en la MISMA imagen, y cada pieza TAPA su anclaje (placas planas + collares más grandes). Con el montado al lado, Claude calcula la posición exacta de cada pieza comparándola con el montado. Los prompts A/B/C de abajo quedan como referencia antigua.

## PROMPT 0 v2 — KIT del chasis (montado + despiece)

```
Crea una imagen PNG con fondo TRANSPARENTE (sin fondo, canal alfa), formato horizontal 1536x1024: un KIT de piezas de un ROBOT-CRIATURA para un videojuego, todo dibujado a la MISMA ESCALA y en vista de PERFIL PURO (lateral exacto, sin perspectiva ni giro de tres cuartos), mirando hacia la DERECHA.

Estilo: dibujo cartoon de videojuego móvil de alta calidad con contorno negro definido, robot futurista y simpático como un robot mascota: carcasa redondeada de placas blancas y gris claro brillante, juntas en gris oscuro, finas líneas de luz neutra blanco azulado (sin colores).

MITAD IZQUIERDA: el robot MONTADO completo: un pequeño DINOSAURIO o DRAGÓN robot cuadrúpedo, ROBUSTO, macizo y con peso, como un anquilosaurio o un dragoncito rechoncho y blindado (nada de perro): torso grande, ancho y alto, muy blindado; cabeza GRANDE y maciza, casi tan alta como el torso, pegada al cuerpo con un cuello corto y grueso; 4 patas cortas, gruesas y fuertes con pies anchos, rectas y bien apoyadas en una línea horizontal. Proporciones aproximadas: el torso y la cabeza juntos ocupan unos dos tercios de la altura total y las patas solo un tercio.

MITAD DERECHA: el DESPIECE EXACTO de ese mismo robot: cada pieza suelta, idéntica a como está puesta en el montado (mismo tamaño, mismo dibujo y misma orientación, sin girarla), bien separadas y sin tocarse:
- CABEZA sola (con su hueco del ojo vacío y sus placas de anclaje vacías)
- TORSO solo (sin patas ni cola), con tres tubos de escape metálicos fijos en el lomo, con la boca del tubo vacía
- PATA DELANTERA CERCANA, PATA TRASERA CERCANA, PATA DELANTERA LEJANA y PATA TRASERA LEJANA (las lejanas un poco más oscuras)
- OJO, BOCA, CUERNO, ANTENA DE ATRÁS, ANTENA DE DELANTE y COLA
- PÁRPADO

Reglas de encaje (MUY IMPORTANTE, para poder intercambiar piezas entre robots):
1. OJO: la cabeza tiene un hueco redondo grande; el ojo es una lente redonda con un aro metálico grueso un poco MÁS GRANDE que el hueco, que lo tapa entero.
2. BOCA: el morro es ancho y la boca tiene MUCHO espacio: debajo del ojo, ocupando toda la parte de abajo y delantera de la cabeza, hay una placa de anclaje plana grande; la boca es un módulo de mandíbula grande que tapa esa placa entera y forma toda la parte de abajo del morro, integrada en la forma de la cabeza (no un parche pegado encima).
3. CUERNO: sale de una placa redonda plana en lo alto de la frente; el cuerno tiene en su base un collar redondo un poco más grande que la placa, que la tapa entera.
4. ANTENAS: dos placas redondas planas pequeñas arriba y detrás de la cabeza; cada antena tiene en su base un collar que tapa su placa entera.
5. COLA: una placa redonda plana en la parte trasera del torso, a media altura; la cola nace de un collar que tapa esa placa entera y se extiende hacia atrás (hacia la izquierda).
6. PATAS: cada pata se une al torso con una rótula redonda en su parte de arriba; las dos patas cercanas van por delante del torso y las dos lejanas por detrás.
7. PÁRPADO: una tapa metálica con la forma exacta del hueco del ojo, del color de la carcasa.
8. En el robot montado no se ve ningún hueco ni placa vacía: cada pieza tapa su anclaje.

Fondo completamente transparente. Sin brillos, resplandor, halos ni sombras fuera del contorno, sin sombra en el suelo, sin texto, sin números, sin etiquetas y sin líneas de guía.
```

## 1. Reglas del sistema (método antiguo) (no cambiar)

- **Un solo chasis** para todas las razas: misma silueta, postura (perfil mirando a la DERECHA) y huecos en el mismo sitio. Cada raza solo cambia piel y colores.
- **Encajes estándar**:
  - OJO: hueco redondo grande con aro metálico (en la cabeza, delante). La lente llena el hueco.
  - BOCA: ranura horizontal con esquinas redondeadas bajo el ojo. La placa llena la ranura.
  - CUERNO: conector redondo de arriba-DELANTE de la cabeza (el más a la derecha de los tres).
  - ANTENAS: los dos conectores redondos de arriba-DETRÁS de la cabeza.
  - COLA: conector redondo en la trasera del torso, a media altura. La cola lleva su conector en el extremo DERECHO.
  - LOMO: 3 tubos fijos en el torso. **No se dibujan efectos**: el juego pone ahí llamas, rayos, raíces, humo, haz y niebla (fxEspalda).
- **Dos versiones por pieza** (v1 / v2), con los nombres de las cartas de `js/datos.js`.
- Todas las piezas de todas las razas encajan en todos los cuerpos (mezclas genéticas).
- Siempre: PNG transparente, sin brillos/halos/sombras fuera del contorno, sin texto. Las imágenes de Manu llegan ya sin fondo: **no recortar ni retocar**, subir tal cual.

## 2. Animación (por eso el cuerpo va desmontado)

Capas, de atrás a delante: patas lejanas → cola → antenas → torso (+tubos con fx) → patas cercanas → cabeza → ojo → párpado → boca → cuerno.

| Pieza | Animación | Pivote |
|---|---|---|
| Torso | respiración (sube/baja 1–2 %) | base |
| Cabeza | cabeceo suave, inclinación al atacar | articulación del cuello |
| Ojo | pupila mira al objetivo (desplaz. leve) | centro del hueco |
| Párpado | parpadeo cada 2–5 s aleatorio, doble a veces | cae desde arriba sobre el hueco redondo |
| Boca | se abre/vibra al atacar | borde izquierdo de la ranura |
| Antenas | muelle (rotación amortiguada) | su conector |
| Cola | balanceo continuo, latigazo al atacar | su conector (extremo derecho) |
| Patas | paso en idle, carrera al embestir, recoil al recibir daño | rótula de arriba |
| Cuerno | fijo; golpe hacia delante al atacar | conector |

## 3. Orden de trabajo para una raza

1. Prompt **A** (cuerpo desnudo + v1 montada + v2 montada) → referencia de cómo queda.
2. Prompt **B** (despiece de piezas genéticas: ojo, boca, cuerno, antenas, cola × 2 versiones).
3. Prompt **C** (despiece del cuerpo para animar: cabeza, torso, 4 patas, párpado).

Para una **raza nueva**: copiar los tres prompts de cualquier raza y cambiar nombre, piel, colores (#hex) y nombres/descripciones de las 10 piezas.

---

## PROMPT 0 — Chasis plantilla (YA HECHO, guardado en img/robots/plantilla.png)

```
Crea una imagen PNG con fondo TRANSPARENTE (sin fondo, canal alfa), formato horizontal 1536x1024, de un ROBOT-CRIATURA para un videojuego, que servirá de PLANTILLA de cuerpo para todas las razas.

Estilo: dibujo cartoon de videojuego móvil de alta calidad con contorno negro definido, robot futurista y simpático pero con carácter, como un robot mascota: carcasa redondeada de placas blancas y gris claro brillante, juntas y articulaciones en gris oscuro, pequeñas líneas de luz neutra (blanco azulado) entre las placas.

Postura y vista: vista de PERFIL completo mirando hacia la DERECHA, cuadrúpedo compacto (como un perrito o un pequeño dinosaurio robot), de pie y quieto, con las 4 patas cortas y robustas apoyadas en una línea horizontal; las patas del lado lejano un poco más oscuras para dar profundidad. Cabeza grande y redondeada unida al cuerpo, en la parte delantera derecha.

MUY IMPORTANTE, huecos de encaje VACÍOS (sin piezas puestas), bien visibles y limpios:
1. OJO: un hueco redondo grande en la parte delantera de la cabeza, con un aro metálico grueso alrededor; por dentro, vacío y oscuro.
2. BOCA: una ranura horizontal rectangular con esquinas redondeadas en el morro, justo debajo del ojo, con marco metálico; por dentro, vacía y oscura.
3. CUERNO: un conector circular plano encima de la frente (arriba y delante de la cabeza).
4. ANTENAS: dos conectores circulares pequeños arriba y detrás de la cabeza.
5. COLA: un conector circular en la parte trasera del cuerpo, a media altura.
6. LOMO: tres tubos de escape metálicos cortos fijos en el lomo, alineados de la cabeza hacia atrás, apuntando hacia arriba y un poco hacia atrás, con la boca del tubo abierta y vacía (sin fuego ni humo).

El robot centrado, ocupando unos dos tercios del ancho de la imagen, con margen alrededor. Fondo completamente transparente. Sin brillos, resplandor, halos ni sombras fuera del contorno, sin sombra en el suelo, sin texto, sin números, sin logotipos.
```

---

## PLASMA

Piel: placas blancas con roca volcánica oscura agrietada y lava naranja/roja, luz #ff4d2e / #ffb02e, tubos de metal ennegrecido.
v1: ojo Brasa · boca Mordida Ígnea · cuerno Magma · antenas Llama · cola Cometa
v2: ojo Ascua · boca Escupefuego · cuerno Pico Brasa · antenas Mecha · cola Látigo Ascua

**A**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con TRES figuras en fila, separadas y del mismo tamaño, todas con EXACTAMENTE el mismo cuerpo, silueta, postura (perfil mirando a la derecha) y posición de los huecos de encaje que la plantilla, en el mismo estilo cartoon con contorno negro.

Raza PLASMA: placas de la carcasa blancas con zonas de roca volcánica oscura agrietada por la que asoma lava naranja y roja brillante, líneas de luz rojo-naranja (#ff4d2e y #ffb02e), los tres tubos del lomo de metal ennegrecido por el calor (sin fuego, la boca vacía).

Figura 1 (izquierda): el CUERPO DESNUDO de la raza, con todos los huecos de encaje vacíos (ojo, boca, cuerno, antenas y cola), igual que la plantilla pero con los colores de PLASMA.
Figura 2 (centro): VERSIÓN 1 montada: ojo "Brasa" (lente redonda de cristal naranja incandescente con pupila de brasa), boca "Mordida Ígnea" (mandíbula metálica con dientes al rojo vivo), cuerno "Magma" (cuerno grueso de roca con grietas de lava), antenas "Llama" (dos antenas finas con una llamita en la punta), cola "Cometa" (cola segmentada que termina en una bola de fuego).
Figura 3 (derecha): VERSIÓN 2 montada: ojo "Ascua" (lente roja con anillos concéntricos como un horno), boca "Escupefuego" (boquilla tipo lanzallamas), cuerno "Pico Brasa" (pico afilado de metal al rojo), antenas "Mecha" (dos mechas cortas con chispas), cola "Látigo Ascua" (cable fino y largo con una chispa en la punta).

Cada pieza debe encajar exactamente en su hueco: el ojo llena el hueco redondo, la boca llena la ranura, el cuerno sale del conector de arriba-delante de la cabeza, las antenas de los dos conectores de arriba-detrás y la cola del conector trasero. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin logotipos.
```

**B**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024: una LÁMINA DE DESPIECE con las piezas sueltas de la raza PLASMA, en el mismo estilo cartoon con contorno negro, a la MISMA ESCALA que tendrían montadas en el cuerpo de la plantilla, todas vistas de perfil y orientadas como irían puestas (mirando a la derecha).

Dos filas, bien separadas, una pieza por hueco, sin que se toquen:
FILA DE ARRIBA (versión 1), de izquierda a derecha: ojo "Brasa" (lente redonda de cristal naranja incandescente con su aro, del tamaño exacto del hueco del ojo), boca "Mordida Ígnea" (mandíbula metálica con dientes al rojo, del tamaño exacto de la ranura de la boca), cuerno "Magma" (cuerno de roca con grietas de lava, con un conector circular en su base abajo), antenas "Llama" (las dos antenas juntas, cada una con su conector circular abajo), cola "Cometa" (cola segmentada con bola de fuego, con el conector circular en su extremo derecho, que es el que se une al cuerpo).
FILA DE ABAJO (versión 2), en el mismo orden y con los mismos conectores: ojo "Ascua", boca "Escupefuego", cuerno "Pico Brasa", antenas "Mecha", cola "Látigo Ascua".

Colores de la raza: rojo-naranja (#ff4d2e, #ffb02e), lava y metal ennegrecido. Fondo completamente transparente, sin brillos ni halos fuera del contorno de cada pieza, sin sombras, sin texto, sin números, sin etiquetas.
```

**C**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024: una LÁMINA DE DESPIECE DEL CUERPO de la raza PLASMA para animarlo en un videojuego, en el mismo estilo cartoon con contorno negro, a la MISMA ESCALA que la plantilla, todo de perfil mirando a la derecha, con las piezas bien separadas sin tocarse:

1. CABEZA sola: con el hueco redondo del ojo y la ranura de la boca vacíos y los tres conectores de arriba vacíos; el cuello termina abajo a la izquierda en una articulación redonda.
2. TORSO solo, sin cabeza y sin patas: con los tres tubos del lomo (boca vacía, sin fuego), el conector de la cola atrás, una articulación redonda delante donde se une el cuello y cuatro rótulas redondas abajo donde se unen las patas.
3. Las CUATRO PATAS sueltas, rectas y verticales: delantera cercana, trasera cercana, delantera lejana y trasera lejana (las dos lejanas un poco más oscuras), cada una con una articulación redonda arriba para girar.
4. PÁRPADO: una tapa metálica en forma de círculo completo, exactamente del tamaño del hueco del ojo, con el color y la textura de la carcasa de la raza, para tapar el ojo al parpadear.

Raza PLASMA: placas blancas con roca volcánica oscura agrietada y lava naranja y roja, líneas de luz rojo-naranja (#ff4d2e y #ffb02e), metal ennegrecido. Fondo completamente transparente, sin brillos ni halos fuera del contorno de cada pieza, sin sombras, sin texto, sin números, sin etiquetas.
```

---

## VOLTIO

Piel: placas blancas y amarillas con franjas de advertencia, bobinas de cobre en las juntas, luz #ffe03a / #fff6a8, tubos con bobinas.
v1: ojo Rayo · boca Chispazo · cuerno Pararrayos · antenas Bobina · cola Cable Cargado
v2: ojo Chispa · boca Pitido Sónico · cuerno Lanza Voltio · antenas Tesla · cola Relámpago

**A**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con TRES figuras en fila, separadas y del mismo tamaño, todas con EXACTAMENTE el mismo cuerpo, silueta, postura (perfil mirando a la derecha) y posición de los huecos de encaje que la plantilla, en el mismo estilo cartoon con contorno negro.

Raza VOLTIO: placas de la carcasa blancas y amarillas con franjas de advertencia, bobinas de cobre visibles en las juntas, líneas de luz amarilla eléctrica (#ffe03a y #fff6a8), los tres tubos del lomo con bobinas enrolladas (sin rayos, la boca vacía).

Figura 1 (izquierda): el CUERPO DESNUDO de la raza, con todos los huecos vacíos (ojo, boca, cuerno, antenas y cola), igual que la plantilla pero con los colores de VOLTIO.
Figura 2 (centro): VERSIÓN 1 montada: ojo "Rayo" (lente redonda amarilla con un rayo dibujado en la pupila), boca "Chispazo" (mandíbula con dos electrodos que echan una chispita), cuerno "Pararrayos" (varilla metálica con bolita de cobre arriba), antenas "Bobina" (dos antenas en espiral de cobre), cola "Cable Cargado" (cable grueso con un enchufe en la punta).
Figura 3 (derecha): VERSIÓN 2 montada: ojo "Chispa" (lente blanca con destellos amarillos), boca "Pitido Sónico" (rejilla de altavoz redonda), cuerno "Lanza Voltio" (cuerno en forma de rayo en zigzag), antenas "Tesla" (dos antenas con bolas metálicas tipo bobina Tesla), cola "Relámpago" (cola rígida en zigzag como un rayo).

Cada pieza debe encajar exactamente en su hueco: el ojo llena el hueco redondo, la boca llena la ranura, el cuerno sale del conector de arriba-delante de la cabeza, las antenas de los dos conectores de arriba-detrás y la cola del conector trasero. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin logotipos.
```

**B**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024: una LÁMINA DE DESPIECE con las piezas sueltas de la raza VOLTIO, en el mismo estilo cartoon con contorno negro, a la MISMA ESCALA que tendrían montadas en el cuerpo de la plantilla, vistas de perfil y orientadas como irían puestas (mirando a la derecha).

Dos filas, bien separadas, una pieza por hueco, sin que se toquen:
FILA DE ARRIBA (versión 1), de izquierda a derecha: ojo "Rayo" (lente redonda con su aro, del tamaño exacto del hueco del ojo), boca "Chispazo" (del tamaño exacto de la ranura de la boca), cuerno "Pararrayos" (con conector circular en la base abajo), antenas "Bobina" (las dos juntas, cada una con su conector circular abajo), cola "Cable Cargado" (con el conector circular en su extremo derecho, que se une al cuerpo).
FILA DE ABAJO (versión 2), en el mismo orden y con los mismos conectores: ojo "Chispa", boca "Pitido Sónico", cuerno "Lanza Voltio", antenas "Tesla", cola "Relámpago".

Colores de la raza: amarillo eléctrico (#ffe03a, #fff6a8), cobre y blanco. Fondo completamente transparente, sin brillos ni halos fuera del contorno de cada pieza, sin sombras, sin texto, sin números, sin etiquetas.
```

**C**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024: una LÁMINA DE DESPIECE DEL CUERPO de la raza VOLTIO para animarlo en un videojuego, en el mismo estilo cartoon con contorno negro, a la MISMA ESCALA que la plantilla, todo de perfil mirando a la derecha, con las piezas bien separadas sin tocarse:

1. CABEZA sola: con el hueco redondo del ojo y la ranura de la boca vacíos y los tres conectores de arriba vacíos; el cuello termina abajo a la izquierda en una articulación redonda.
2. TORSO solo, sin cabeza y sin patas: con los tres tubos del lomo (boca vacía, sin rayos), el conector de la cola atrás, una articulación redonda delante donde se une el cuello y cuatro rótulas redondas abajo donde se unen las patas.
3. Las CUATRO PATAS sueltas, rectas y verticales: delantera cercana, trasera cercana, delantera lejana y trasera lejana (las dos lejanas un poco más oscuras), cada una con una articulación redonda arriba para girar.
4. PÁRPADO: una tapa metálica en forma de círculo completo, exactamente del tamaño del hueco del ojo, con el color y la textura de la carcasa de la raza, para tapar el ojo al parpadear.

Raza VOLTIO: placas blancas y amarillas con franjas de advertencia, bobinas de cobre, líneas de luz amarilla eléctrica (#ffe03a y #fff6a8). Fondo completamente transparente, sin brillos ni halos fuera del contorno de cada pieza, sin sombras, sin texto, sin números, sin etiquetas.
```

---

## BIO

Piel: placas blancas con corteza y musgo, hojas y brotes entre juntas, luz #19ff6a / #b6ff3a, tubos con enredaderas.
v1: ojo Brote · boca Mordisco Savia · cuerno Espina Rosal · antenas Hoja · cola Raíz
v2: ojo Clorofila · boca Brote Bucal · cuerno Bellota Blindada · antenas Musgo · cola Liana

**A**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con TRES figuras en fila, separadas y del mismo tamaño, todas con EXACTAMENTE el mismo cuerpo, silueta, postura (perfil mirando a la derecha) y posición de los huecos de encaje que la plantilla, en el mismo estilo cartoon con contorno negro.

Raza BIO: placas de la carcasa blancas con zonas de corteza y musgo, pequeñas hojas y brotes saliendo entre las juntas, líneas de luz verde (#19ff6a y #b6ff3a), los tres tubos del lomo de metal con enredaderas alrededor (sin raíces saliendo, la boca vacía).

Figura 1 (izquierda): el CUERPO DESNUDO de la raza, con todos los huecos vacíos (ojo, boca, cuerno, antenas y cola), igual que la plantilla pero con los colores de BIO.
Figura 2 (centro): VERSIÓN 1 montada: ojo "Brote" (lente redonda verde con pupila en forma de semilla), boca "Mordisco Savia" (mandíbula de madera y metal con gotitas de savia), cuerno "Espina Rosal" (cuerno curvo con espinas), antenas "Hoja" (dos antenas que terminan en hojas), cola "Raíz" (cola de raíz trenzada).
Figura 3 (derecha): VERSIÓN 2 montada: ojo "Clorofila" (lente verde lima con vetas de hoja), boca "Brote Bucal" (boca con un pequeño brote que sale), cuerno "Bellota Blindada" (cuerno con forma de bellota metálica), antenas "Musgo" (dos antenas cortas cubiertas de musgo), cola "Liana" (liana larga y flexible con una hoja en la punta).

Cada pieza debe encajar exactamente en su hueco: el ojo llena el hueco redondo, la boca llena la ranura, el cuerno sale del conector de arriba-delante de la cabeza, las antenas de los dos conectores de arriba-detrás y la cola del conector trasero. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin logotipos.
```

**B**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024: una LÁMINA DE DESPIECE con las piezas sueltas de la raza BIO, en el mismo estilo cartoon con contorno negro, a la MISMA ESCALA que tendrían montadas en el cuerpo de la plantilla, vistas de perfil y orientadas como irían puestas (mirando a la derecha).

Dos filas, bien separadas, una pieza por hueco, sin que se toquen:
FILA DE ARRIBA (versión 1), de izquierda a derecha: ojo "Brote" (lente redonda con su aro, del tamaño exacto del hueco del ojo), boca "Mordisco Savia" (del tamaño exacto de la ranura de la boca), cuerno "Espina Rosal" (con conector circular en la base abajo), antenas "Hoja" (las dos juntas, cada una con su conector circular abajo), cola "Raíz" (con el conector circular en su extremo derecho, que se une al cuerpo).
FILA DE ABAJO (versión 2), en el mismo orden y con los mismos conectores: ojo "Clorofila", boca "Brote Bucal", cuerno "Bellota Blindada", antenas "Musgo", cola "Liana".

Colores de la raza: verde (#19ff6a, #b6ff3a), madera, musgo y blanco. Fondo completamente transparente, sin brillos ni halos fuera del contorno de cada pieza, sin sombras, sin texto, sin números, sin etiquetas.
```

**C**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024: una LÁMINA DE DESPIECE DEL CUERPO de la raza BIO para animarlo en un videojuego, en el mismo estilo cartoon con contorno negro, a la MISMA ESCALA que la plantilla, todo de perfil mirando a la derecha, con las piezas bien separadas sin tocarse:

1. CABEZA sola: con el hueco redondo del ojo y la ranura de la boca vacíos y los tres conectores de arriba vacíos; el cuello termina abajo a la izquierda en una articulación redonda.
2. TORSO solo, sin cabeza y sin patas: con los tres tubos del lomo (boca vacía, sin raíces), el conector de la cola atrás, una articulación redonda delante donde se une el cuello y cuatro rótulas redondas abajo donde se unen las patas.
3. Las CUATRO PATAS sueltas, rectas y verticales: delantera cercana, trasera cercana, delantera lejana y trasera lejana (las dos lejanas un poco más oscuras), cada una con una articulación redonda arriba para girar.
4. PÁRPADO: una tapa metálica en forma de círculo completo, exactamente del tamaño del hueco del ojo, con el color y la textura de la carcasa de la raza, para tapar el ojo al parpadear.

Raza BIO: placas blancas con corteza y musgo, hojas y brotes entre las juntas, líneas de luz verde (#19ff6a y #b6ff3a). Fondo completamente transparente, sin brillos ni halos fuera del contorno de cada pieza, sin sombras, sin texto, sin números, sin etiquetas.
```

---

## CROMO

Piel: acero cromado plata y azul acero, remaches y blindaje atornillado, luz #9fc2e0 / #eef6ff, tubos de acero pulido.
v1: ojo Remache · boca Mandíbula Hierro · cuerno Taladro · antenas Perno · cola Muelle
v2: ojo Acero · boca Triturador · cuerno Ariete · antenas Radar · cola Maza

**A**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con TRES figuras en fila, separadas y del mismo tamaño, todas con EXACTAMENTE el mismo cuerpo, silueta, postura (perfil mirando a la derecha) y posición de los huecos de encaje que la plantilla, en el mismo estilo cartoon con contorno negro.

Raza CROMO: carcasa de acero cromado pulido gris plata y azul acero, con remaches grandes y placas de blindaje atornilladas, líneas de luz azul hielo (#9fc2e0 y #eef6ff), los tres tubos del lomo de acero pulido (sin humo, la boca vacía).

Figura 1 (izquierda): el CUERPO DESNUDO de la raza, con todos los huecos vacíos (ojo, boca, cuerno, antenas y cola), igual que la plantilla pero con los colores de CROMO.
Figura 2 (centro): VERSIÓN 1 montada: ojo "Remache" (lente redonda azul con un aro lleno de remaches), boca "Mandíbula Hierro" (mandíbula blindada cuadrada), cuerno "Taladro" (broca de taladro en espiral), antenas "Perno" (dos antenas cortas tipo tornillo), cola "Muelle" (cola en forma de muelle metálico).
Figura 3 (derecha): VERSIÓN 2 montada: ojo "Acero" (lente gris con mira telescópica), boca "Triturador" (boca con rodillos dentados), cuerno "Ariete" (cuerno ancho y plano como un ariete), antenas "Radar" (dos antenas con platos de radar pequeños), cola "Maza" (cola que termina en una bola de pinchos metálica).

Cada pieza debe encajar exactamente en su hueco: el ojo llena el hueco redondo, la boca llena la ranura, el cuerno sale del conector de arriba-delante de la cabeza, las antenas de los dos conectores de arriba-detrás y la cola del conector trasero. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin logotipos.
```

**B**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024: una LÁMINA DE DESPIECE con las piezas sueltas de la raza CROMO, en el mismo estilo cartoon con contorno negro, a la MISMA ESCALA que tendrían montadas en el cuerpo de la plantilla, vistas de perfil y orientadas como irían puestas (mirando a la derecha).

Dos filas, bien separadas, una pieza por hueco, sin que se toquen:
FILA DE ARRIBA (versión 1), de izquierda a derecha: ojo "Remache" (lente redonda con su aro, del tamaño exacto del hueco del ojo), boca "Mandíbula Hierro" (del tamaño exacto de la ranura de la boca), cuerno "Taladro" (con conector circular en la base abajo), antenas "Perno" (las dos juntas, cada una con su conector circular abajo), cola "Muelle" (con el conector circular en su extremo derecho, que se une al cuerpo).
FILA DE ABAJO (versión 2), en el mismo orden y con los mismos conectores: ojo "Acero", boca "Triturador", cuerno "Ariete", antenas "Radar", cola "Maza".

Colores de la raza: acero cromado plata y azul (#9fc2e0, #eef6ff). Fondo completamente transparente, sin brillos ni halos fuera del contorno de cada pieza, sin sombras, sin texto, sin números, sin etiquetas.
```

**C**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024: una LÁMINA DE DESPIECE DEL CUERPO de la raza CROMO para animarlo en un videojuego, en el mismo estilo cartoon con contorno negro, a la MISMA ESCALA que la plantilla, todo de perfil mirando a la derecha, con las piezas bien separadas sin tocarse:

1. CABEZA sola: con el hueco redondo del ojo y la ranura de la boca vacíos y los tres conectores de arriba vacíos; el cuello termina abajo a la izquierda en una articulación redonda.
2. TORSO solo, sin cabeza y sin patas: con los tres tubos del lomo (boca vacía, sin humo), el conector de la cola atrás, una articulación redonda delante donde se une el cuello y cuatro rótulas redondas abajo donde se unen las patas.
3. Las CUATRO PATAS sueltas, rectas y verticales: delantera cercana, trasera cercana, delantera lejana y trasera lejana (las dos lejanas un poco más oscuras), cada una con una articulación redonda arriba para girar.
4. PÁRPADO: una tapa metálica en forma de círculo completo, exactamente del tamaño del hueco del ojo, con el color y la textura de la carcasa de la raza, para tapar el ojo al parpadear.

Raza CROMO: acero cromado pulido plata y azul acero, remaches grandes y blindaje atornillado, líneas de luz azul hielo (#9fc2e0 y #eef6ff). Fondo completamente transparente, sin brillos ni halos fuera del contorno de cada pieza, sin sombras, sin texto, sin números, sin etiquetas.
```

---

## CUÁNTICO

Piel: placas blancas con paneles de cristal cian translúcido y circuitos, cristales prismáticos, luz #00e5ff / #8af9ff, tubos con anillos de cristal.
v1: ojo Prisma · boca Rayo Qubit · cuerno Fractal · antenas Cristal · cola Bucle
v2: ojo Qubit · boca Eco Cuántico · cuerno Punta Prisma · antenas Onda · cola Hélice

**A**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con TRES figuras en fila, separadas y del mismo tamaño, todas con EXACTAMENTE el mismo cuerpo, silueta, postura (perfil mirando a la derecha) y posición de los huecos de encaje que la plantilla, en el mismo estilo cartoon con contorno negro.

Raza CUÁNTICO: placas de la carcasa blancas con paneles de cristal translúcido cian que dejan ver circuitos luminosos dentro, pequeños cristales prismáticos incrustados, líneas de luz cian (#00e5ff y #8af9ff), los tres tubos del lomo con anillos de cristal (sin haz de luz, la boca vacía).

Figura 1 (izquierda): el CUERPO DESNUDO de la raza, con todos los huecos vacíos (ojo, boca, cuerno, antenas y cola), igual que la plantilla pero con los colores de CUÁNTICO.
Figura 2 (centro): VERSIÓN 1 montada: ojo "Prisma" (lente redonda de cristal cian tallada como un prisma), boca "Rayo Qubit" (boquilla con un pequeño núcleo de energía), cuerno "Fractal" (cuerno de cristales que se ramifican), antenas "Cristal" (dos antenas que terminan en cristales flotantes), cola "Bucle" (cola enrollada en forma de símbolo de infinito).
Figura 3 (derecha): VERSIÓN 2 montada: ojo "Qubit" (lente con un átomo de órbitas dentro), boca "Eco Cuántico" (boca con ondas concéntricas), cuerno "Punta Prisma" (cuerno de un solo cristal largo y afilado), antenas "Onda" (dos antenas onduladas), cola "Hélice" (cola que termina en una hélice de cristal).

Cada pieza debe encajar exactamente en su hueco: el ojo llena el hueco redondo, la boca llena la ranura, el cuerno sale del conector de arriba-delante de la cabeza, las antenas de los dos conectores de arriba-detrás y la cola del conector trasero. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin logotipos.
```

**B**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024: una LÁMINA DE DESPIECE con las piezas sueltas de la raza CUÁNTICO, en el mismo estilo cartoon con contorno negro, a la MISMA ESCALA que tendrían montadas en el cuerpo de la plantilla, vistas de perfil y orientadas como irían puestas (mirando a la derecha).

Dos filas, bien separadas, una pieza por hueco, sin que se toquen:
FILA DE ARRIBA (versión 1), de izquierda a derecha: ojo "Prisma" (lente redonda con su aro, del tamaño exacto del hueco del ojo), boca "Rayo Qubit" (del tamaño exacto de la ranura de la boca), cuerno "Fractal" (con conector circular en la base abajo), antenas "Cristal" (las dos juntas, cada una con su conector circular abajo), cola "Bucle" (con el conector circular en su extremo derecho, que se une al cuerpo).
FILA DE ABAJO (versión 2), en el mismo orden y con los mismos conectores: ojo "Qubit", boca "Eco Cuántico", cuerno "Punta Prisma", antenas "Onda", cola "Hélice".

Colores de la raza: cian (#00e5ff, #8af9ff), cristal translúcido y blanco. Fondo completamente transparente, sin brillos ni halos fuera del contorno de cada pieza, sin sombras, sin texto, sin números, sin etiquetas.
```

**C**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024: una LÁMINA DE DESPIECE DEL CUERPO de la raza CUÁNTICO para animarlo en un videojuego, en el mismo estilo cartoon con contorno negro, a la MISMA ESCALA que la plantilla, todo de perfil mirando a la derecha, con las piezas bien separadas sin tocarse:

1. CABEZA sola: con el hueco redondo del ojo y la ranura de la boca vacíos y los tres conectores de arriba vacíos; el cuello termina abajo a la izquierda en una articulación redonda.
2. TORSO solo, sin cabeza y sin patas: con los tres tubos del lomo (boca vacía, sin haz de luz), el conector de la cola atrás, una articulación redonda delante donde se une el cuello y cuatro rótulas redondas abajo donde se unen las patas.
3. Las CUATRO PATAS sueltas, rectas y verticales: delantera cercana, trasera cercana, delantera lejana y trasera lejana (las dos lejanas un poco más oscuras), cada una con una articulación redonda arriba para girar.
4. PÁRPADO: una tapa metálica en forma de círculo completo, exactamente del tamaño del hueco del ojo, con el color y la textura de la carcasa de la raza, para tapar el ojo al parpadear.

Raza CUÁNTICO: placas blancas con paneles de cristal translúcido cian y circuitos luminosos, cristales prismáticos, líneas de luz cian (#00e5ff y #8af9ff). Fondo completamente transparente, sin brillos ni halos fuera del contorno de cada pieza, sin sombras, sin texto, sin números, sin etiquetas.
```

---

## SOMBRA

Piel: placas negras y gris muy oscuro con brillo morado, bordes afilados como escamas, luz #b14bff / #ff4fd8, tubos oscuros con bordes en pico.
v1: ojo Eclipse · boca Susurro Umbra · cuerno Asta Venenosa · antenas Asta · cola Aguijón
v2: ojo Umbra · boca Colmillo Nocturno · cuerno Eclipse · antenas Niebla · cola Espectro

**A**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con TRES figuras en fila, separadas y del mismo tamaño, todas con EXACTAMENTE el mismo cuerpo, silueta, postura (perfil mirando a la derecha) y posición de los huecos de encaje que la plantilla, en el mismo estilo cartoon con contorno negro.

Raza SOMBRA: carcasa de placas negras y gris muy oscuro con brillo morado, bordes afilados como escamas, líneas de luz morada y magenta (#b14bff y #ff4fd8), los tres tubos del lomo oscuros con bordes en pico (sin humo, la boca vacía).

Figura 1 (izquierda): el CUERPO DESNUDO de la raza, con todos los huecos vacíos (ojo, boca, cuerno, antenas y cola), igual que la plantilla pero con los colores de SOMBRA.
Figura 2 (centro): VERSIÓN 1 montada: ojo "Eclipse" (lente redonda negra con un anillo de luz magenta como un eclipse), boca "Susurro Umbra" (boca estrecha con rejilla de la que sale un hilo de niebla morada), cuerno "Asta Venenosa" (cuerno curvo con gotas moradas en la punta), antenas "Asta" (dos antenas finas y curvas como cuernos pequeños), cola "Aguijón" (cola segmentada con aguijón).
Figura 3 (derecha): VERSIÓN 2 montada: ojo "Umbra" (lente morada con pupila rasgada), boca "Colmillo Nocturno" (mandíbula con dos colmillos largos), cuerno "Eclipse" (cuerno con una media luna en la punta), antenas "Niebla" (dos antenas que se deshacen en niebla morada en la punta), cola "Espectro" (cola fantasmal que se difumina en niebla).

Cada pieza debe encajar exactamente en su hueco: el ojo llena el hueco redondo, la boca llena la ranura, el cuerno sale del conector de arriba-delante de la cabeza, las antenas de los dos conectores de arriba-detrás y la cola del conector trasero. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin logotipos.
```

**B**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024: una LÁMINA DE DESPIECE con las piezas sueltas de la raza SOMBRA, en el mismo estilo cartoon con contorno negro, a la MISMA ESCALA que tendrían montadas en el cuerpo de la plantilla, vistas de perfil y orientadas como irían puestas (mirando a la derecha).

Dos filas, bien separadas, una pieza por hueco, sin que se toquen:
FILA DE ARRIBA (versión 1), de izquierda a derecha: ojo "Eclipse" (lente redonda con su aro, del tamaño exacto del hueco del ojo), boca "Susurro Umbra" (del tamaño exacto de la ranura de la boca), cuerno "Asta Venenosa" (con conector circular en la base abajo), antenas "Asta" (las dos juntas, cada una con su conector circular abajo), cola "Aguijón" (con el conector circular en su extremo derecho, que se une al cuerpo).
FILA DE ABAJO (versión 2), en el mismo orden y con los mismos conectores: ojo "Umbra", boca "Colmillo Nocturno", cuerno "Eclipse", antenas "Niebla", cola "Espectro".

Colores de la raza: negro y morado con luz magenta (#b14bff, #ff4fd8). Fondo completamente transparente, sin brillos ni halos fuera del contorno de cada pieza, sin sombras, sin texto, sin números, sin etiquetas.
```

**C**
```
Te adjunto la PLANTILLA del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024: una LÁMINA DE DESPIECE DEL CUERPO de la raza SOMBRA para animarlo en un videojuego, en el mismo estilo cartoon con contorno negro, a la MISMA ESCALA que la plantilla, todo de perfil mirando a la derecha, con las piezas bien separadas sin tocarse:

1. CABEZA sola: con el hueco redondo del ojo y la ranura de la boca vacíos y los tres conectores de arriba vacíos; el cuello termina abajo a la izquierda en una articulación redonda.
2. TORSO solo, sin cabeza y sin patas: con los tres tubos del lomo (boca vacía, sin humo), el conector de la cola atrás, una articulación redonda delante donde se une el cuello y cuatro rótulas redondas abajo donde se unen las patas.
3. Las CUATRO PATAS sueltas, rectas y verticales: delantera cercana, trasera cercana, delantera lejana y trasera lejana (las dos lejanas un poco más oscuras), cada una con una articulación redonda arriba para girar.
4. PÁRPADO: una tapa metálica en forma de círculo completo, exactamente del tamaño del hueco del ojo, con el color y la textura de la carcasa de la raza, para tapar el ojo al parpadear.

Raza SOMBRA: placas negras y gris muy oscuro con brillo morado, bordes afilados como escamas, líneas de luz morada y magenta (#b14bff y #ff4fd8). Fondo completamente transparente, sin brillos ni halos fuera del contorno de cada pieza, sin sombras, sin texto, sin números, sin etiquetas.
```

---

## KIT APROBADO (8-12-2026): `img/robots/plantilla_kit.png`
Dinosaurio/rinoceronte robusto. El despiece de la derecha NO es copia exacta del montado, pero sus piezas encajan entre sí: Claude monta el robot a partir del DESPIECE. Adjuntar SIEMPRE este kit en los prompts de raza.

### Prompt de raza — KIT versión 1 (ejemplo PLASMA; para otra raza cambiar piel, colores y piezas)
```
Te adjunto el KIT del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que el kit adjunto: a la izquierda el robot montado y a la derecha el despiece, con las MISMAS piezas, en la MISMA posición, con la MISMA forma, el MISMO tamaño y la MISMA orientación (perfil mirando a la derecha). No cambies la silueta del cuerpo, la cabeza, el torso, las patas ni el párpado, ni la forma ni el tamaño de los collares y placas de anclaje: solo cambia la piel, los colores y el diseño de las piezas genéticas.

Raza PLASMA: placas blancas con zonas de roca volcánica oscura agrietada por la que asoma lava naranja y roja brillante, líneas de luz rojo-naranja (#ff4d2e y #ffb02e), metal ennegrecido por el calor; los tres tubos del lomo de metal ennegrecido, con la boca vacía (sin fuego).

Piezas genéticas de esta versión (cada una con el mismo collar o aro de anclaje que en el kit, ocupando el mismo sitio):
- OJO "Brasa": lente redonda de cristal naranja incandescente con pupila de brasa.
- BOCA "Mordida Ígnea": mandíbula metálica con dientes al rojo vivo.
- CUERNO "Magma": cuerno grueso de roca con grietas de lava.
- ANTENAS "Llama": dos antenas finas con una llamita en la punta.
- COLA "Cometa": cola segmentada que termina en una bola de fuego.

Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números, sin etiquetas.
```

### Prompt de raza — piezas versión 2
```
Te adjunto el KIT del robot-criatura. Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que el kit adjunto (robot montado a la izquierda y despiece a la derecha, mismas piezas, mismas posiciones, misma forma, mismo tamaño y misma orientación, perfil mirando a la derecha), pintado con la piel de la raza PLASMA: placas blancas con roca volcánica oscura agrietada y lava naranja y roja, líneas de luz rojo-naranja (#ff4d2e y #ffb02e), metal ennegrecido; tubos del lomo con la boca vacía.

No cambies la silueta del cuerpo, la cabeza, el torso, las patas ni el párpado, ni la forma ni el tamaño de los collares y placas de anclaje. Cambia SOLO el diseño de estas piezas genéticas (versión 2), cada una con el mismo collar o aro de anclaje y en el mismo sitio:
- OJO "Ascua": lente roja con anillos concéntricos como un horno.
- BOCA "Escupefuego": mandíbula con una boquilla tipo lanzallamas.
- CUERNO "Pico Brasa": pico afilado de metal al rojo.
- ANTENAS "Mecha": dos mechas cortas con chispas en la punta.
- COLA "Látigo Ascua": cable fino y largo con una chispa en la punta.

Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números, sin etiquetas.
```

---

## GUÍA 0 (aprobada por Manu): `img/robots/guia0.png` — salió con el prompt 0 v3 de abajo (bulldog robot). Adjuntarla en los prompts de raza.

## PROMPT 0 v3 (8-12-2026) — kit robusto con despiece "recortado" del montado
El kit v2 montado por piezas no gustó (poco robusto, piezas que no casan). Se adjunta como referencia de estilo un robot antiguo (img/piezas/pura_cromo.webp / pura_plasma.webp en PNG).

```
Te adjunto una imagen de REFERENCIA DE ESTILO: un robot-criatura de mi juego. Quiero ese mismo nivel de detalle y robustez (placas de blindaje gruesas, remaches, juntas mecánicas, volumen y peso), pero en una versión NEUTRA para usarla de plantilla.

Crea una imagen PNG con fondo TRANSPARENTE (sin fondo, canal alfa), formato horizontal 1536x1024, que sea una HOJA DE MONTAJE de un robot-criatura para videojuego, todo a la MISMA ESCALA y en vista de PERFIL PURO (lateral exacto, sin perspectiva), mirando hacia la DERECHA.

EL ROBOT: un robot cuadrúpedo con la complexión de un BULLDOG INGLÉS: pequeñito, gordo, cabezón y muy robusto. CABEZA ENORME y ancha (casi tan grande como el cuerpo), con morro chato y mandíbula ancha y fuerte, pegada al cuerpo con un cuello muy corto y grueso; cuerpo corto, ancho, bajo y pesado, con el pecho ancho y cubierto de placas de blindaje gruesas; 4 patas cortas, gruesas y separadas, con pies anchos y garras metálicas, bien plantadas en el suelo. Carcasa en blanco y gris metálico neutro, juntas gris oscuro y finas líneas de luz blanco azulado (sin colores de raza). Estilo cartoon de videojuego de alta calidad con contorno negro definido.

MITAD IZQUIERDA: el robot MONTADO, completo.

MITAD DERECHA: el MISMO robot DESMONTADO, como si hubieras cogido el robot de la izquierda y lo hubieras separado por sus juntas. Las piezas deben ser EXACTAMENTE las del robot montado: mismo tamaño, mismo dibujo, mismas placas y detalles, misma orientación (sin girar ni redibujar). Si las vuelves a juntar, deben formar el robot de la izquierda sin que se note ninguna diferencia.

Cómo se separa (MUY IMPORTANTE):
- Cada pieza se dibuja COMPLETA, incluida la parte que en el montado queda tapada por otra pieza (por ejemplo, la parte de atrás de la cabeza que entra en el cuello, o la parte de arriba de cada pata que entra en el cuerpo). Así, al montarlas una encima de otra, no quedan huecos.
- Piezas del cuerpo: CABEZA (con el hueco del ojo vacío y sin boca, cuerno ni antenas), TORSO con el cuello (sin cabeza, sin patas y sin cola, con tres tubos de escape fijos en el lomo con la boca vacía), PATA DELANTERA CERCANA, PATA TRASERA CERCANA, PATA DELANTERA LEJANA y PATA TRASERA LEJANA (las lejanas un poco más oscuras), y PÁRPADO (una tapa metálica con la forma del ojo).
- Piezas intercambiables: OJO, BOCA, CUERNO, ANTENA DE ATRÁS, ANTENA DE DELANTE y COLA.

Cómo encajan las piezas intercambiables (para poder cambiarlas entre robots):
1. OJO: lente redonda grande con un aro metálico grueso que tapa por completo el hueco del ojo de la cabeza.
2. BOCA: un módulo de mandíbula grande y macizo que forma toda la parte de abajo y delantera del morro, siguiendo la forma de la cabeza: al montarlo, cabeza y boca parecen una sola pieza robusta, no un parche pegado.
3. CUERNO: nace de un collar redondo que se asienta en lo alto de la frente.
4. ANTENAS: cada una nace de un collar redondo pequeño arriba y detrás de la cabeza.
5. COLA: gruesa, nace de un collar redondo en la parte trasera del torso, a media altura, y se extiende hacia atrás (hacia la izquierda).
6. En el robot montado no se ve ningún hueco, placa vacía ni pieza flotando: todo encaja y se ve sólido.

Las piezas del despiece van bien separadas entre sí, sin tocarse, ordenadas en filas. Fondo completamente transparente. Sin brillos, resplandor, halos ni sombras fuera del contorno, sin sombra en el suelo, sin texto, sin números, sin etiquetas y sin flechas ni líneas de guía.
```

### Montaje oficial de la guía 0 (hecho por Manu en Photoshop)
`img/robots/guia0_montaje_manu.png`. Posiciones (esquina superior izquierda de cada pieza de `img/robots/guia0_piezas/`, en px de ese montaje):
pata3 (182,473) · pata4 (498,478) [patas lejanas, detrás] · cola (35,285) [la de Manu, volteada] · antena 2 (422,77) girada -15° · torso (136,275) · pata1 (96,505) · pata2 (356,485) [cercanas] · antena 1 (378,94) · cabeza (406,242) · ojo (485,322) · boca (420,409) · cuerno (561,136). El párpado no se ve: tapa el ojo al parpadear.
Orden de capas: patas lejanas → cola → antenas → torso → patas cercanas → cabeza → ojo → párpado → boca → cuerno.
Esta guía es además el CROMO versión 1 (Taladro, Radar, Maza), ya en el juego.


## PROMPTS DE RAZA CON LA GUÍA 0 (adjuntar img/robots/guia0.png)
El guía 0 es CROMO v1 (ojo, boca Mandíbula Hierro, cuerno Taladro, antenas Radar); su cola Maza es la cola v2 de Cromo.

### PLASMA — versión 1
```
Te adjunto la GUÍA del robot-criatura (robot montado a la izquierda y despiece a la derecha). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que la guía: el robot montado a la izquierda y el despiece a la derecha, con las mismas piezas en el mismo sitio, con la MISMA forma, el MISMO tamaño y la MISMA orientación (perfil mirando a la derecha). No dibujes el párpado.

No cambies la silueta de la cabeza, el torso ni las patas, ni la posición de los anclajes: cambia la piel y los colores de todo el robot, y el diseño de las piezas intercambiables (ojo, boca, cuerno, antenas y cola), que deben tener un tamaño parecido y nacer del mismo sitio que en la guía.

Raza PLASMA: placas blancas con zonas de roca volcánica oscura agrietada por la que asoma lava naranja y roja brillante, metal ennegrecido por el calor, líneas de luz rojo-naranja (#ff4d2e y #ffb02e); los tres tubos del lomo de metal ennegrecido con la boca vacía (sin fuego).

Piezas intercambiables de esta versión:
- OJO "Brasa": lente de cristal naranja incandescente con pupila de brasa.
- BOCA "Mordida Ígnea": mandíbula maciza con dientes al rojo vivo.
- CUERNO "Cuerno Magma": cuerno grueso de roca con grietas de lava.
- ANTENAS "Llama": dos antenas con una llama en la punta.
- COLA "Cola Cometa": cola segmentada que termina en una bola de fuego.

Mismo nivel de detalle y robustez que la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números y sin etiquetas.
```

### PLASMA — versión 2
```
Te adjunto la GUÍA del robot-criatura (robot montado a la izquierda y despiece a la derecha). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que la guía: el robot montado a la izquierda y el despiece a la derecha, con las mismas piezas en el mismo sitio, con la MISMA forma, el MISMO tamaño y la MISMA orientación (perfil mirando a la derecha). No dibujes el párpado.

No cambies la silueta de la cabeza, el torso ni las patas, ni la posición de los anclajes: cambia la piel y los colores de todo el robot, y el diseño de las piezas intercambiables (ojo, boca, cuerno, antenas y cola), que deben tener un tamaño parecido y nacer del mismo sitio que en la guía.

Raza PLASMA: placas blancas con zonas de roca volcánica oscura agrietada por la que asoma lava naranja y roja brillante, metal ennegrecido por el calor, líneas de luz rojo-naranja (#ff4d2e y #ffb02e); los tres tubos del lomo de metal ennegrecido con la boca vacía (sin fuego).

Piezas intercambiables de esta versión:
- OJO "Ascua": lente roja con anillos concéntricos como un horno.
- BOCA "Escupefuego": mandíbula con una boquilla tipo lanzallamas.
- CUERNO "Pico Brasa": pico afilado de metal al rojo.
- ANTENAS "Mecha": dos mechas con chispas en la punta.
- COLA "Látigo Ascua": cable largo y flexible con una chispa en la punta.

Mismo nivel de detalle y robustez que la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números y sin etiquetas.
```

### VOLTIO — versión 1
```
Te adjunto la GUÍA del robot-criatura (robot montado a la izquierda y despiece a la derecha). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que la guía: el robot montado a la izquierda y el despiece a la derecha, con las mismas piezas en el mismo sitio, con la MISMA forma, el MISMO tamaño y la MISMA orientación (perfil mirando a la derecha). No dibujes el párpado.

No cambies la silueta de la cabeza, el torso ni las patas, ni la posición de los anclajes: cambia la piel y los colores de todo el robot, y el diseño de las piezas intercambiables (ojo, boca, cuerno, antenas y cola), que deben tener un tamaño parecido y nacer del mismo sitio que en la guía.

Raza VOLTIO: placas blancas y amarillas con franjas de advertencia, bobinas de cobre en las juntas, líneas de luz amarilla eléctrica (#ffe03a y #fff6a8); los tres tubos del lomo con bobinas de cobre y la boca vacía (sin rayos).

Piezas intercambiables de esta versión:
- OJO "Rayo": lente amarilla con un rayo en la pupila.
- BOCA "Chispazo": mandíbula con dos electrodos que echan chispas.
- CUERNO "Pararrayos": varilla metálica gruesa con una bola de cobre en la punta.
- ANTENAS "Bobina": dos antenas en espiral de cobre.
- COLA "Cable Cargado": cable grueso con un enchufe en la punta.

Mismo nivel de detalle y robustez que la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números y sin etiquetas.
```

### VOLTIO — versión 2
```
Te adjunto la GUÍA del robot-criatura (robot montado a la izquierda y despiece a la derecha). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que la guía: el robot montado a la izquierda y el despiece a la derecha, con las mismas piezas en el mismo sitio, con la MISMA forma, el MISMO tamaño y la MISMA orientación (perfil mirando a la derecha). No dibujes el párpado.

No cambies la silueta de la cabeza, el torso ni las patas, ni la posición de los anclajes: cambia la piel y los colores de todo el robot, y el diseño de las piezas intercambiables (ojo, boca, cuerno, antenas y cola), que deben tener un tamaño parecido y nacer del mismo sitio que en la guía.

Raza VOLTIO: placas blancas y amarillas con franjas de advertencia, bobinas de cobre en las juntas, líneas de luz amarilla eléctrica (#ffe03a y #fff6a8); los tres tubos del lomo con bobinas de cobre y la boca vacía (sin rayos).

Piezas intercambiables de esta versión:
- OJO "Chispa": lente blanca con destellos amarillos.
- BOCA "Pitido Sónico": mandíbula con una rejilla de altavoz.
- CUERNO "Lanza Voltio": cuerno en forma de rayo en zigzag.
- ANTENAS "Tesla": dos antenas con bolas metálicas tipo bobina Tesla.
- COLA "Cola Relámpago": cola rígida en zigzag como un rayo.

Mismo nivel de detalle y robustez que la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números y sin etiquetas.
```

### BIO — versión 1
```
Te adjunto la GUÍA del robot-criatura (robot montado a la izquierda y despiece a la derecha). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que la guía: el robot montado a la izquierda y el despiece a la derecha, con las mismas piezas en el mismo sitio, con la MISMA forma, el MISMO tamaño y la MISMA orientación (perfil mirando a la derecha). No dibujes el párpado.

No cambies la silueta de la cabeza, el torso ni las patas, ni la posición de los anclajes: cambia la piel y los colores de todo el robot, y el diseño de las piezas intercambiables (ojo, boca, cuerno, antenas y cola), que deben tener un tamaño parecido y nacer del mismo sitio que en la guía.

Raza BIO: placas blancas con zonas de corteza y musgo, hojas y brotes saliendo entre las juntas, líneas de luz verde (#19ff6a y #b6ff3a); los tres tubos del lomo con enredaderas alrededor y la boca vacía.

Piezas intercambiables de esta versión:
- OJO "Brote": lente verde con pupila en forma de semilla.
- BOCA "Mordisco Savia": mandíbula de madera y metal con gotas de savia.
- CUERNO "Espina Rosal": cuerno curvo con espinas.
- ANTENAS "Hoja": dos antenas que terminan en hojas.
- COLA "Cola Raíz": cola de raíces trenzadas.

Mismo nivel de detalle y robustez que la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números y sin etiquetas.
```

### BIO — versión 2
```
Te adjunto la GUÍA del robot-criatura (robot montado a la izquierda y despiece a la derecha). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que la guía: el robot montado a la izquierda y el despiece a la derecha, con las mismas piezas en el mismo sitio, con la MISMA forma, el MISMO tamaño y la MISMA orientación (perfil mirando a la derecha). No dibujes el párpado.

No cambies la silueta de la cabeza, el torso ni las patas, ni la posición de los anclajes: cambia la piel y los colores de todo el robot, y el diseño de las piezas intercambiables (ojo, boca, cuerno, antenas y cola), que deben tener un tamaño parecido y nacer del mismo sitio que en la guía.

Raza BIO: placas blancas con zonas de corteza y musgo, hojas y brotes saliendo entre las juntas, líneas de luz verde (#19ff6a y #b6ff3a); los tres tubos del lomo con enredaderas alrededor y la boca vacía.

Piezas intercambiables de esta versión:
- OJO "Clorofila": lente verde lima con vetas de hoja.
- BOCA "Brote Bucal": mandíbula con un brote verde que sale.
- CUERNO "Bellota Blindada": cuerno con forma de bellota metálica.
- ANTENAS "Musgo": dos antenas cortas cubiertas de musgo.
- COLA "Liana": liana larga con una hoja en la punta.

Mismo nivel de detalle y robustez que la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números y sin etiquetas.
```

### CUÁNTICO — versión 1
```
Te adjunto la GUÍA del robot-criatura (robot montado a la izquierda y despiece a la derecha). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que la guía: el robot montado a la izquierda y el despiece a la derecha, con las mismas piezas en el mismo sitio, con la MISMA forma, el MISMO tamaño y la MISMA orientación (perfil mirando a la derecha). No dibujes el párpado.

No cambies la silueta de la cabeza, el torso ni las patas, ni la posición de los anclajes: cambia la piel y los colores de todo el robot, y el diseño de las piezas intercambiables (ojo, boca, cuerno, antenas y cola), que deben tener un tamaño parecido y nacer del mismo sitio que en la guía.

Raza CUÁNTICO: placas blancas con paneles de cristal translúcido cian que dejan ver circuitos luminosos, cristales prismáticos incrustados, líneas de luz cian (#00e5ff y #8af9ff); los tres tubos del lomo con anillos de cristal y la boca vacía (sin haz de luz).

Piezas intercambiables de esta versión:
- OJO "Prisma": lente de cristal cian tallada como un prisma.
- BOCA "Rayo Qubit": mandíbula con un núcleo de energía en el centro.
- CUERNO "Fractal": cuerno de cristales que se ramifican.
- ANTENAS "Cristal": dos antenas con cristales flotantes en la punta.
- COLA "Cola Bucle": cola enrollada en forma de símbolo de infinito.

Mismo nivel de detalle y robustez que la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números y sin etiquetas.
```

### CUÁNTICO — versión 2
```
Te adjunto la GUÍA del robot-criatura (robot montado a la izquierda y despiece a la derecha). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que la guía: el robot montado a la izquierda y el despiece a la derecha, con las mismas piezas en el mismo sitio, con la MISMA forma, el MISMO tamaño y la MISMA orientación (perfil mirando a la derecha). No dibujes el párpado.

No cambies la silueta de la cabeza, el torso ni las patas, ni la posición de los anclajes: cambia la piel y los colores de todo el robot, y el diseño de las piezas intercambiables (ojo, boca, cuerno, antenas y cola), que deben tener un tamaño parecido y nacer del mismo sitio que en la guía.

Raza CUÁNTICO: placas blancas con paneles de cristal translúcido cian que dejan ver circuitos luminosos, cristales prismáticos incrustados, líneas de luz cian (#00e5ff y #8af9ff); los tres tubos del lomo con anillos de cristal y la boca vacía (sin haz de luz).

Piezas intercambiables de esta versión:
- OJO "Qubit": lente con un átomo de órbitas dentro.
- BOCA "Eco Cuántico": mandíbula con ondas concéntricas luminosas.
- CUERNO "Punta Prisma": cuerno de un solo cristal largo y afilado.
- ANTENAS "Onda": dos antenas onduladas.
- COLA "Hélice Cuántica": cola que termina en una hélice de cristal.

Mismo nivel de detalle y robustez que la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números y sin etiquetas.
```

### SOMBRA — versión 1
```
Te adjunto la GUÍA del robot-criatura (robot montado a la izquierda y despiece a la derecha). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que la guía: el robot montado a la izquierda y el despiece a la derecha, con las mismas piezas en el mismo sitio, con la MISMA forma, el MISMO tamaño y la MISMA orientación (perfil mirando a la derecha). No dibujes el párpado.

No cambies la silueta de la cabeza, el torso ni las patas, ni la posición de los anclajes: cambia la piel y los colores de todo el robot, y el diseño de las piezas intercambiables (ojo, boca, cuerno, antenas y cola), que deben tener un tamaño parecido y nacer del mismo sitio que en la guía.

Raza SOMBRA: placas negras y gris muy oscuro con brillo morado, bordes afilados como escamas, líneas de luz morada y magenta (#b14bff y #ff4fd8); los tres tubos del lomo oscuros con bordes en pico y la boca vacía (sin humo).

Piezas intercambiables de esta versión:
- OJO "Eclipse": lente negra con un anillo de luz magenta como un eclipse.
- BOCA "Susurro Umbra": mandíbula estrecha con rejilla de la que sale niebla morada.
- CUERNO "Asta Venenosa": cuerno curvo con gotas moradas en la punta.
- ANTENAS "Asta": dos antenas finas y curvas como cuernos pequeños.
- COLA "Aguijón": cola segmentada con aguijón.

Mismo nivel de detalle y robustez que la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números y sin etiquetas.
```

### SOMBRA — versión 2
```
Te adjunto la GUÍA del robot-criatura (robot montado a la izquierda y despiece a la derecha). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que la guía: el robot montado a la izquierda y el despiece a la derecha, con las mismas piezas en el mismo sitio, con la MISMA forma, el MISMO tamaño y la MISMA orientación (perfil mirando a la derecha). No dibujes el párpado.

No cambies la silueta de la cabeza, el torso ni las patas, ni la posición de los anclajes: cambia la piel y los colores de todo el robot, y el diseño de las piezas intercambiables (ojo, boca, cuerno, antenas y cola), que deben tener un tamaño parecido y nacer del mismo sitio que en la guía.

Raza SOMBRA: placas negras y gris muy oscuro con brillo morado, bordes afilados como escamas, líneas de luz morada y magenta (#b14bff y #ff4fd8); los tres tubos del lomo oscuros con bordes en pico y la boca vacía (sin humo).

Piezas intercambiables de esta versión:
- OJO "Umbra": lente morada con pupila rasgada.
- BOCA "Colmillo Nocturno": mandíbula con dos colmillos largos.
- CUERNO "Cuerno Eclipse": cuerno con una media luna en la punta.
- ANTENAS "Niebla": dos antenas que se deshacen en niebla morada.
- COLA "Cola Espectro": cola fantasmal que se difumina en niebla.

Mismo nivel de detalle y robustez que la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números y sin etiquetas.
```

### CROMO — versión 2
```
Te adjunto la GUÍA del robot-criatura (robot montado a la izquierda y despiece a la derecha). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con EXACTAMENTE la misma composición que la guía: el robot montado a la izquierda y el despiece a la derecha, con las mismas piezas en el mismo sitio, con la MISMA forma, el MISMO tamaño y la MISMA orientación (perfil mirando a la derecha). No dibujes el párpado.

No cambies la silueta de la cabeza, el torso ni las patas, ni la posición de los anclajes: cambia la piel y los colores de todo el robot, y el diseño de las piezas intercambiables (ojo, boca, cuerno, antenas y cola), que deben tener un tamaño parecido y nacer del mismo sitio que en la guía.

Raza CROMO: acero cromado gris plata y azul acero con remaches grandes y blindaje atornillado, igual que la guía, líneas de luz azul hielo (#9fc2e0 y #eef6ff); los tres tubos del lomo de acero con la boca vacía (sin humo).

Piezas intercambiables de esta versión:
- OJO "Acero": lente gris con mira telescópica.
- BOCA "Triturador": mandíbula con rodillos dentados.
- CUERNO "Ariete": cuerno ancho y plano como un ariete.
- ANTENAS "Perno": dos antenas cortas tipo tornillo.
- COLA "Cola Muelle": cola en forma de muelle metálico grueso.

Mismo nivel de detalle y robustez que la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números y sin etiquetas.
```

## PARPADEO: prompts de los ojos (adjuntar img/robots/ojos/ojos_<raza>.png)

**Ojos de Plasma**
```
Te adjunto los dos OJOS de la raza PLASMA de mi videojuego (a la izquierda el de la versión 1 y a la derecha el de la versión 2). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con la ANIMACIÓN DE PARPADEO de los dos ojos en fotogramas: DOS FILAS (arriba el ojo de la izquierda y abajo el de la derecha) y en cada fila 4 fotogramas del mismo ojo, de izquierda a derecha: 1) abierto, igual que el adjunto; 2) el párpado tapa un tercio de la lente; 3) tapa dos tercios; 4) cerrado del todo.

El ojo (el aro metálico y la lente) tiene que ser EXACTAMENTE igual en los 4 fotogramas: mismo tamaño, misma posición dentro de su casilla y mismo dibujo. Solo cambia el párpado: una tapa curva de metal ennegrecido con grietas de lava naranja que baja desde arriba por dentro del aro tapando la lente, con el borde de abajo curvo y una fina línea de luz rojo-naranja.

Los 8 fotogramas en una cuadrícula regular de 4 columnas y 2 filas, todos del mismo tamaño, bien separados y sin tocarse. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombras, sin texto y sin números.
```

**Ojos de Voltio**
```
Te adjunto los dos OJOS de la raza VOLTIO de mi videojuego (a la izquierda el de la versión 1 y a la derecha el de la versión 2). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con la ANIMACIÓN DE PARPADEO de los dos ojos en fotogramas: DOS FILAS (arriba el ojo de la izquierda y abajo el de la derecha) y en cada fila 4 fotogramas del mismo ojo, de izquierda a derecha: 1) abierto, igual que el adjunto; 2) el párpado tapa un tercio de la lente; 3) tapa dos tercios; 4) cerrado del todo.

El ojo (el aro metálico y la lente) tiene que ser EXACTAMENTE igual en los 4 fotogramas: mismo tamaño, misma posición dentro de su casilla y mismo dibujo. Solo cambia el párpado: una tapa curva de metal amarillo con franjas de advertencia negras que baja desde arriba por dentro del aro tapando la lente, con el borde de abajo curvo y una fina línea de luz amarilla.

Los 8 fotogramas en una cuadrícula regular de 4 columnas y 2 filas, todos del mismo tamaño, bien separados y sin tocarse. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombras, sin texto y sin números.
```

**Ojos de Bio**
```
Te adjunto los dos OJOS de la raza BIO de mi videojuego (a la izquierda el de la versión 1 y a la derecha el de la versión 2). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con la ANIMACIÓN DE PARPADEO de los dos ojos en fotogramas: DOS FILAS (arriba el ojo de la izquierda y abajo el de la derecha) y en cada fila 4 fotogramas del mismo ojo, de izquierda a derecha: 1) abierto, igual que el adjunto; 2) el párpado tapa un tercio de la lente; 3) tapa dos tercios; 4) cerrado del todo.

El ojo (el aro metálico y la lente) tiene que ser EXACTAMENTE igual en los 4 fotogramas: mismo tamaño, misma posición dentro de su casilla y mismo dibujo. Solo cambia el párpado: una tapa curva de corteza de madera con musgo verde que baja desde arriba por dentro del aro tapando la lente, con el borde de abajo curvo y una fina línea de luz verde.

Los 8 fotogramas en una cuadrícula regular de 4 columnas y 2 filas, todos del mismo tamaño, bien separados y sin tocarse. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombras, sin texto y sin números.
```

**Ojos de Cromo**
```
Te adjunto los dos OJOS de la raza CROMO de mi videojuego (a la izquierda el de la versión 1 y a la derecha el de la versión 2). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con la ANIMACIÓN DE PARPADEO de los dos ojos en fotogramas: DOS FILAS (arriba el ojo de la izquierda y abajo el de la derecha) y en cada fila 4 fotogramas del mismo ojo, de izquierda a derecha: 1) abierto, igual que el adjunto; 2) el párpado tapa un tercio de la lente; 3) tapa dos tercios; 4) cerrado del todo.

El ojo (el aro metálico y la lente) tiene que ser EXACTAMENTE igual en los 4 fotogramas: mismo tamaño, misma posición dentro de su casilla y mismo dibujo. Solo cambia el párpado: una tapa curva de acero cromado gris plata con remaches que baja desde arriba por dentro del aro tapando la lente, con el borde de abajo curvo y una fina línea de luz azul hielo.

Los 8 fotogramas en una cuadrícula regular de 4 columnas y 2 filas, todos del mismo tamaño, bien separados y sin tocarse. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombras, sin texto y sin números.
```

**Ojos de Cuántico**
```
Te adjunto los dos OJOS de la raza CUÁNTICO de mi videojuego (a la izquierda el de la versión 1 y a la derecha el de la versión 2). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con la ANIMACIÓN DE PARPADEO de los dos ojos en fotogramas: DOS FILAS (arriba el ojo de la izquierda y abajo el de la derecha) y en cada fila 4 fotogramas del mismo ojo, de izquierda a derecha: 1) abierto, igual que el adjunto; 2) el párpado tapa un tercio de la lente; 3) tapa dos tercios; 4) cerrado del todo.

El ojo (el aro metálico y la lente) tiene que ser EXACTAMENTE igual en los 4 fotogramas: mismo tamaño, misma posición dentro de su casilla y mismo dibujo. Solo cambia el párpado: una tapa curva de placa blanca con un borde de cristal cian que baja desde arriba por dentro del aro tapando la lente, con el borde de abajo curvo y una fina línea de luz cian.

Los 8 fotogramas en una cuadrícula regular de 4 columnas y 2 filas, todos del mismo tamaño, bien separados y sin tocarse. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombras, sin texto y sin números.
```

**Ojos de Sombra**
```
Te adjunto los dos OJOS de la raza SOMBRA de mi videojuego (a la izquierda el de la versión 1 y a la derecha el de la versión 2). Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con la ANIMACIÓN DE PARPADEO de los dos ojos en fotogramas: DOS FILAS (arriba el ojo de la izquierda y abajo el de la derecha) y en cada fila 4 fotogramas del mismo ojo, de izquierda a derecha: 1) abierto, igual que el adjunto; 2) el párpado tapa un tercio de la lente; 3) tapa dos tercios; 4) cerrado del todo.

El ojo (el aro metálico y la lente) tiene que ser EXACTAMENTE igual en los 4 fotogramas: mismo tamaño, misma posición dentro de su casilla y mismo dibujo. Solo cambia el párpado: una tapa curva de metal negro con bordes afilados que baja desde arriba por dentro del aro tapando la lente, con el borde de abajo curvo y una fina línea de luz magenta.

Los 8 fotogramas en una cuadrícula regular de 4 columnas y 2 filas, todos del mismo tamaño, bien separados y sin tocarse. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombras, sin texto y sin números.
```

## COLAS en S (adjuntar img/robots/guia_cola.png). Hueco de la cola en el montaje de la guía 0: (150,450)

**Colas de Plasma**
```
Te adjunto la GUÍA DE LA COLA de mi robot-criatura: el robot gris sin cola, con un círculo rojo que marca el hueco de la parte trasera del cuerpo donde se enchufa la cola, y a la derecha una cola gris de ejemplo con la forma que quiero: forma de S, con un collar redondo en su base (marcado en rojo).

Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con DOS FILAS:
- Fila de arriba: a la izquierda, el MISMO robot gris de la guía (sin cambiarle nada: misma forma, tamaño, colores y posición) con la cola "Cola Cometa" puesta; a la derecha, esa misma cola suelta.
- Fila de abajo: igual, pero con la cola "Látigo Ascua".

Cómo es cada cola:
- Nace de un collar redondo metálico, del mismo tamaño que el círculo rojo, que se enchufa justo en ese hueco de la parte trasera del cuerpo (el collar tapa el hueco entero).
- Tiene FORMA DE S: sale del cuerpo hacia atrás (hacia la izquierda) bajando un poco, hace una curva y sube, terminando con la punta arriba y hacia atrás, como en el ejemplo. Gruesa en la base y más fina hacia la punta.
- La cola suelta de la derecha es EXACTAMENTE igual que la puesta (mismo tamaño, mismo dibujo y misma orientación), con su collar a la derecha.

Raza PLASMA, con piel de placas blancas con roca volcánica agrietada y lava naranja y roja, metal ennegrecido:
- Cola "Cola Cometa": cola segmentada de roca con grietas de lava que termina en una bola de fuego.
- Cola "Látigo Ascua": cable flexible de metal ennegrecido con grietas de lava y una chispa encendida en la punta.

Mismo estilo cartoon de alta calidad que el robot, con contorno negro. No dibujes el círculo rojo ni ninguna marca de la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números.
```

**Colas de Voltio**
```
Te adjunto la GUÍA DE LA COLA de mi robot-criatura: el robot gris sin cola, con un círculo rojo que marca el hueco de la parte trasera del cuerpo donde se enchufa la cola, y a la derecha una cola gris de ejemplo con la forma que quiero: forma de S, con un collar redondo en su base (marcado en rojo).

Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con DOS FILAS:
- Fila de arriba: a la izquierda, el MISMO robot gris de la guía (sin cambiarle nada: misma forma, tamaño, colores y posición) con la cola "Cable Cargado" puesta; a la derecha, esa misma cola suelta.
- Fila de abajo: igual, pero con la cola "Cola Relámpago".

Cómo es cada cola:
- Nace de un collar redondo metálico, del mismo tamaño que el círculo rojo, que se enchufa justo en ese hueco de la parte trasera del cuerpo (el collar tapa el hueco entero).
- Tiene FORMA DE S: sale del cuerpo hacia atrás (hacia la izquierda) bajando un poco, hace una curva y sube, terminando con la punta arriba y hacia atrás, como en el ejemplo. Gruesa en la base y más fina hacia la punta.
- La cola suelta de la derecha es EXACTAMENTE igual que la puesta (mismo tamaño, mismo dibujo y misma orientación), con su collar a la derecha.

Raza VOLTIO, con piel de metal amarillo con franjas de advertencia negras y bobinas de cobre:
- Cola "Cable Cargado": cable grueso negro con anillos amarillos que termina en un enchufe metálico.
- Cola "Cola Relámpago": segmentos amarillos en zigzag como un rayo que termina en una punta de rayo.

Mismo estilo cartoon de alta calidad que el robot, con contorno negro. No dibujes el círculo rojo ni ninguna marca de la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números.
```

**Colas de Bio**
```
Te adjunto la GUÍA DE LA COLA de mi robot-criatura: el robot gris sin cola, con un círculo rojo que marca el hueco de la parte trasera del cuerpo donde se enchufa la cola, y a la derecha una cola gris de ejemplo con la forma que quiero: forma de S, con un collar redondo en su base (marcado en rojo).

Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con DOS FILAS:
- Fila de arriba: a la izquierda, el MISMO robot gris de la guía (sin cambiarle nada: misma forma, tamaño, colores y posición) con la cola "Cola Raíz" puesta; a la derecha, esa misma cola suelta.
- Fila de abajo: igual, pero con la cola "Liana".

Cómo es cada cola:
- Nace de un collar redondo metálico, del mismo tamaño que el círculo rojo, que se enchufa justo en ese hueco de la parte trasera del cuerpo (el collar tapa el hueco entero).
- Tiene FORMA DE S: sale del cuerpo hacia atrás (hacia la izquierda) bajando un poco, hace una curva y sube, terminando con la punta arriba y hacia atrás, como en el ejemplo. Gruesa en la base y más fina hacia la punta.
- La cola suelta de la derecha es EXACTAMENTE igual que la puesta (mismo tamaño, mismo dibujo y misma orientación), con su collar a la derecha.

Raza BIO, con piel de metal blanco con corteza, musgo y hojas verdes:
- Cola "Cola Raíz": raíces de madera trenzadas con hojas verdes.
- Cola "Liana": liana verde con hojas que termina en una hoja grande.

Mismo estilo cartoon de alta calidad que el robot, con contorno negro. No dibujes el círculo rojo ni ninguna marca de la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números.
```

**Colas de Cromo**
```
Te adjunto la GUÍA DE LA COLA de mi robot-criatura: el robot gris sin cola, con un círculo rojo que marca el hueco de la parte trasera del cuerpo donde se enchufa la cola, y a la derecha una cola gris de ejemplo con la forma que quiero: forma de S, con un collar redondo en su base (marcado en rojo).

Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con DOS FILAS:
- Fila de arriba: a la izquierda, el MISMO robot gris de la guía (sin cambiarle nada: misma forma, tamaño, colores y posición) con la cola "Cola Muelle" puesta; a la derecha, esa misma cola suelta.
- Fila de abajo: igual, pero con la cola "Maza".

Cómo es cada cola:
- Nace de un collar redondo metálico, del mismo tamaño que el círculo rojo, que se enchufa justo en ese hueco de la parte trasera del cuerpo (el collar tapa el hueco entero).
- Tiene FORMA DE S: sale del cuerpo hacia atrás (hacia la izquierda) bajando un poco, hace una curva y sube, terminando con la punta arriba y hacia atrás, como en el ejemplo. Gruesa en la base y más fina hacia la punta.
- La cola suelta de la derecha es EXACTAMENTE igual que la puesta (mismo tamaño, mismo dibujo y misma orientación), con su collar a la derecha.

Raza CROMO, con piel de acero cromado gris plata con remaches y luces azul hielo:
- Cola "Cola Muelle": muelle metálico grueso de acero.
- Cola "Maza": segmentos de acero que terminan en una bola de pinchos metálica.

Mismo estilo cartoon de alta calidad que el robot, con contorno negro. No dibujes el círculo rojo ni ninguna marca de la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números.
```

**Colas de Cuántico**
```
Te adjunto la GUÍA DE LA COLA de mi robot-criatura: el robot gris sin cola, con un círculo rojo que marca el hueco de la parte trasera del cuerpo donde se enchufa la cola, y a la derecha una cola gris de ejemplo con la forma que quiero: forma de S, con un collar redondo en su base (marcado en rojo).

Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con DOS FILAS:
- Fila de arriba: a la izquierda, el MISMO robot gris de la guía (sin cambiarle nada: misma forma, tamaño, colores y posición) con la cola "Cola Bucle" puesta; a la derecha, esa misma cola suelta.
- Fila de abajo: igual, pero con la cola "Hélice Cuántica".

Cómo es cada cola:
- Nace de un collar redondo metálico, del mismo tamaño que el círculo rojo, que se enchufa justo en ese hueco de la parte trasera del cuerpo (el collar tapa el hueco entero).
- Tiene FORMA DE S: sale del cuerpo hacia atrás (hacia la izquierda) bajando un poco, hace una curva y sube, terminando con la punta arriba y hacia atrás, como en el ejemplo. Gruesa en la base y más fina hacia la punta.
- La cola suelta de la derecha es EXACTAMENTE igual que la puesta (mismo tamaño, mismo dibujo y misma orientación), con su collar a la derecha.

Raza CUÁNTICO, con piel de placas blancas con cristal translúcido cian y circuitos luminosos:
- Cola "Cola Bucle": segmentos blancos con cristal cian cuya punta se enrolla formando un bucle de infinito.
- Cola "Hélice Cuántica": doble hélice de cristal cian que termina en un cristal afilado.

Mismo estilo cartoon de alta calidad que el robot, con contorno negro. No dibujes el círculo rojo ni ninguna marca de la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números.
```

**Colas de Sombra**
```
Te adjunto la GUÍA DE LA COLA de mi robot-criatura: el robot gris sin cola, con un círculo rojo que marca el hueco de la parte trasera del cuerpo donde se enchufa la cola, y a la derecha una cola gris de ejemplo con la forma que quiero: forma de S, con un collar redondo en su base (marcado en rojo).

Crea una imagen PNG con fondo TRANSPARENTE (sin fondo), formato horizontal 1536x1024, con DOS FILAS:
- Fila de arriba: a la izquierda, el MISMO robot gris de la guía (sin cambiarle nada: misma forma, tamaño, colores y posición) con la cola "Aguijón" puesta; a la derecha, esa misma cola suelta.
- Fila de abajo: igual, pero con la cola "Cola Espectro".

Cómo es cada cola:
- Nace de un collar redondo metálico, del mismo tamaño que el círculo rojo, que se enchufa justo en ese hueco de la parte trasera del cuerpo (el collar tapa el hueco entero).
- Tiene FORMA DE S: sale del cuerpo hacia atrás (hacia la izquierda) bajando un poco, hace una curva y sube, terminando con la punta arriba y hacia atrás, como en el ejemplo. Gruesa en la base y más fina hacia la punta.
- La cola suelta de la derecha es EXACTAMENTE igual que la puesta (mismo tamaño, mismo dibujo y misma orientación), con su collar a la derecha.

Raza SOMBRA, con piel de metal negro con bordes afilados y luces moradas y magenta:
- Cola "Aguijón": cola segmentada negra con bordes afilados que termina en un aguijón morado.
- Cola "Cola Espectro": niebla morada fantasmal que sale del collar y se difumina en la punta.

Mismo estilo cartoon de alta calidad que el robot, con contorno negro. No dibujes el círculo rojo ni ninguna marca de la guía. Fondo completamente transparente, sin brillos ni halos fuera del contorno, sin sombra en el suelo, sin texto, sin números.
```
