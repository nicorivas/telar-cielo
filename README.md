# cielo

El cielo de cualquier lugar y momento, en ocho proyecciones. Un módulo de [telar](https://github.com/nicorivas/telar)
que abre una app en el panel.

## Qué hace

- **Lugar**: una lista (Santiago, Atacama, Paranal, Punta Arenas, Pascua, los polos…) o latitud y longitud a mano,
  con su zona horaria.
- **Momento**: fecha y hora en esa zona, «ahora», pasos de una hora y un día, y el tiempo corriendo (de 1 min/s a
  1 día/s; el día sideral deja las estrellas quietas y mueve el Sol, la Luna y los planetas).
- **Proyecciones**, catorce. Centradas en un punto: estereográfica (la del astrolabio), ojo de pez (equidistante),
  Lambert de igual área, ortográfica y gnomónica (los círculos máximos salen rectos: así se trazan los meteoros).
  De todo el cielo: Mollweide, Hammer-Aitoff, Natural Earth II, equirectangular, Miller, cónica equidistante
  (paralelos de 20° y 60°), Mollweide interrumpida (dos lóbulos arriba, tres abajo), hemisferios de Mollweide y
  Peirce quincuncial (conforme, en un cuadrado: con el cénit al centro, el cielo visible es el rombo y el suelo queda en
  las cuatro esquinas). Las del mapa de la Tierra se aplican en el marco de la vista: su «ecuador» es el horizonte
  cuando se mira al frente. «Comparar» pone tres lado a lado, cada una con su selector.
- **Mirar**: arrastrar mueve la vista, la rueda o el pellizco acercan, y los botones apuntan al cénit o a un punto
  cardinal. El cielo se ve desde adentro: mirando hacia arriba con el norte arriba, el este queda a la izquierda.
- **Capas**: figuras y nombres de las constelaciones, estrellas con nombre, Sol, Luna con su fase y planetas,
  el plano y el centro de la galaxia, la grilla de altura y acimut, el ecuador celeste con los polos y la eclíptica, el suelo, la luz del día (el sol
  apaga las estrellas según su altura) y la magnitud límite. Un clic en un objeto dice qué es y dónde está.

## Agrupar las estrellas

En «qué se ve», las estrellas se agrupan de cuatro formas:

- **Figura**: las constelaciones de siempre.
- **Origen**: catorce familias de estrellas que nacieron juntas (cúmulos, asociaciones y el grupo de la Osa Mayor), unidas
  por el árbol más corto entre sus estrellas. Las líneas son solo para verlas; no existen. Un clic en la leyenda mira hacia allá.
- **Distancia**: cada estrella con el color de su distancia; un clic en la leyenda deja solo esa capa.
- **Vida**: con una fecha de nacimiento, el dibujo de una vida. La luz de ese día crece como una esfera: a los d años alcanza
  las estrellas que están a d años luz, y se unen en ese orden. En dorado, lo alcanzado; punteado, lo que falta hasta los 100. Con un
  aro, la última alcanzada (hasta magnitud 5). Se elige qué tan brillantes son las que se unen, y la edad, o se ve pasar entera. La
  fecha se guarda solo en la máquina (ver «Lo que recuerda»). Arriba a la derecha, el Sol al nacer: las manchas de ese mes, en qué punto del ciclo de unos
  11 años estaba y la curva hasta hoy. El dato es mensual (`sol.py` y `datos/sol.json`: serie de WDC-SILSO, Observatorio Real de Bélgica,
  CC BY-NC 4.0, bajada de NOAA/SWPC); los seis meses de los extremos no tienen promedio de 13 meses y usan el del mes. El año de llegada puede errar en meses, más en las lejanas.

`familias.py` escribe `datos/familias.json` desde el catálogo [HYG v4.1](https://github.com/astronexus/HYG-Database)
(CC BY-SA 4.0). La pertenencia es por posición, distancia y movimiento común, con cortes elegidos aquí: son candidatas, no una lista
oficial. Las distancias son de Hipparcos: más allá de unos 500 años luz, la de una estrella sola puede errar mucho (las del
cinturón de Orión salen de 700 a 2.000), y por eso la de cada familia se toma de la literatura. Faltan 106 estrellas sin distancia.

## Las vistas

- **El cielo**: como se ve desde ahí, en cualquiera de las catorce proyecciones.
- **La galaxia**: desde afuera, a escala, en un zoom continuo desde la órbita de la Tierra hasta la Vía Láctea: el sistema solar con
  los planetas donde están, las estrellas en su lugar, las familias, el brazo de Orión y la galaxia. Se gira arrastrando, se mira
  de frente o de canto, y se puede viajar de una punta a la otra. Con una fecha de nacimiento (modo «vida») se ven la esfera de luz y lo
  que el Sol ha recorrido desde entonces. El centro está a 26.700 años luz y el Sol a 65 sobre el plano, a 230 km/s. Los brazos y la
  barra son un dibujo aproximado, con puntos al azar sobre espirales que pasan por las posiciones medidas por Reid y otros (2019).
- **Carta galáctica**: hacia dónde quedaba cada planeta, visto desde el Sol, en una fecha de nacimiento o en la del cielo: 0° es el centro
  de la galaxia y 90° el avance del Sol. Trae una lectura simbólica: los rasgos salen de cómo es cada planeta, el ritmo de su órbita, y la
  dirección de su ángulo, que mezcla los dos ejes que lo rodean según cuánto pesa cada uno, sin casilleros. Con una segunda fecha,
  compara dos cartas planeta por planeta. Con la hora y el lugar se agrega la
  mirada: hacia qué parte de la galaxia apuntaba el cenit. Sin ellos se calcula a mediodía UTC, sin mirada. Medido contra astropy en cuatro fechas, a menos de 0,04°.
- **Carta astral**: la rueda del horóscopo para ese lugar y momento, en pergamino, con tinta sepia, rúbricas en
  bermellón y una tinta por elemento. Zodíaco tropical y posiciones geocéntricas. El Ascendente va a la izquierda y el
  zodíaco gira contra el reloj. Muestra los doce signos con su nombre siguiendo el arco, las casas (Placidus,
  iguales o de signo entero; cerca de los polos, donde Placidus no existe, pasa sola a casas iguales y lo dice) y los
  cuatro ángulos con su grado. Están el Sol, la Luna, los ocho planetas y Plutón, con su grado y la marca de retrógrado;
  los nodos lunares medios, y la Parte de la Fortuna (de día, Asc + Luna − Sol; de noche, al revés). Los aspectos
  mayores van como líneas: conjunción, sextil, cuadratura, trígono y oposición, con orbes de 5° a 8°, más 2° para las
  luminarias. La tabla de al lado da la posición, la casa y la dignidad (domicilio, exaltación, exilio o caída, con
  los regentes modernos para los transpersonales), los elementos y las modalidades, la secta, el regente del día, la
  fase de la Luna y los aspectos ordenados por orbe. En una pantalla angosta, la tabla se abre con su botón.

Comprobado: el Ascendente queda a altura 0 y por el este; en la carta de J2000 en Londres da 24°16′ Aries con el Medio
Cielo en 9°36′ Capricornio. Las posiciones de los diez cuerpos del 1-ene-2000 a mediodía calzan con las efemérides de
referencia a pocos minutos de arco (Plutón por la serie de Schlyter, válida de 1800 a 2100).

## La interfaz

El cielo ocupa toda la página. Arriba a la izquierda, en texto, dicen el lugar, la fecha y cómo están el Sol y la Luna
(un clic abre lo suyo). Abajo, una barra de íconos: lugar, fecha y hora, correr el tiempo (o la barra espaciadora),
proyección, comparar, qué se ve, hacia dónde mirar, alejar y acercar. Cada ícono abre una tarjeta; Esc o un clic en el
cielo la cierra. El estilo es el de shadcn/ui (zinc, oscuro), escrito en CSS propio porque el lienzo no tiene red ni
React; los íconos son Codicons, la letra de íconos de telar, recortada a los que se usan (`datos/codicon.ttf`,
CC BY 4.0, de Microsoft; el recorte necesita `fontTools` y `brotli` al armar).

## Cómo está hecho

- `cielo.py armar` junta `web/plantilla.html` con los datos de `datos/` y escribe `app.html` (250 KB): el lienzo
  de telar no tiene red, así que todo va dentro. `cielo.py --pagina` es lo que telar abre.
- Estrellas: 5.044 hasta magnitud 6, las figuras de las 89 constelaciones y sus nombres en español, de
  [d3-celestial](https://github.com/ofrohn/d3-celestial) (BSD-3, `datos/LICENSE-d3-celestial`). Se precesan
  de J2000 a la fecha (Lieske 1977); no se aplica el movimiento propio.
- Sol, Luna y planetas: los elementos orbitales de Paul Schlyter, con las perturbaciones mayores de la Luna,
  Júpiter, Saturno y Urano, y la paralaje de la Luna (hasta 1°). Sin refracción.

## Cuánto se puede confiar

Las proyecciones: las inversas de Miller, la cónica y las interrumpidas vuelven al punto de partida con un error de
1e-14. Peirce sale de la integral elíptica ∫dt/√(1+t⁴) con Carlson RF en complejos, medida contra cuadratura numérica
(1e-8 o mejor, también cerca de las esquinas); en el horizonte justo, un argumento cae sobre el corte de la raíz y se
evalúa apenas dentro del disco. Natural Earth II y Peirce no tienen inversa, así que su cielo y su suelo se pintan con
una malla de 3° en vez de píxel a píxel.


Medido contra eventos conocidos: en el eclipse total del 8-abr-2024 en Dallas (18:42 UTC) el Sol y la Luna quedan
a 0,03° y el Sol a 64,6° de altura; la conjunción de Júpiter y Saturno del 21-dic-2020 da 5,9′ (fue 6,1′); la luna
llena del 3-ene-2026 da 99,9 % iluminada y la nueva del 18-ene-2026, 0,1 %. Lejos del presente se degrada:
siglos, bien; milenios, aproximado (las estrellas no se mueven y las órbitas se desvían).

## Instalar

```sh
telar modulos instalar --enlazar ~/src/telar-cielo   # desde esta carpeta, para desarrollarlo
```

## Lo que recuerda

La vista, el lugar, la proyección, las capas, las fechas de nacimiento y lo demás que se elige, menos el momento: al abrirla, el cielo es
el de ahora. En telar queda en `~/.local/state/telar-cielo/memoria.json`, uno por máquina, porque el lienzo no tiene
`localStorage`; abierta suelta en un navegador, en su `localStorage`.

## Qué pide

Escribir en `~/.local/state/telar-cielo`. Nada más, ni red.
