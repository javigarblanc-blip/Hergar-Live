# Taller del gol en 3D
El visor no usa esta carpeta: son las herramientas para preparar cada gol (se ejecutan aparte).
- `fit.py`: con las líneas del campo y los palos marcados en varios fotogramas, calcula la cámara y pasa los pies de cada niño a metros.
- `mk.py`: suaviza las posiciones y saca `DATOS` (cada 0,1 s) para la página del gol.
- `caras.py`: saca las facciones de la foto de cada niño (valores puestos a mano por foto).
- `cuerpo.py`: genera `modelo.js` (cuerpo, ropa, cabeza y peinados). Cada peinado nuevo se añade en `EST`.
- `pose.js`: movimiento y golpeos (`GOL`); es el mismo código que va dentro de la página.
La página de cada gol (`../AAAA-MM-DD-goleador/index.html`) es la fuente: se copia y se cambian DATOS, jugadores (`J`), golpeos, cámaras y rótulos.

## Ejemplo completo: `adrian-cabrerizos/` (camara lejos y moviendose)
1. `cam.py`: unas lineas y palos marcados en 8 fotogramas; calcula la camara y sigue su movimiento con el fondo.
2. `track.py` y `pos.py`: detectan a los jugadores y pasan los pies a metros. `bola.py`: altura del balon con la gravedad.
3. `datos.py`: recorridos finales (se retocan a mano para que la bota toque el balon). `pagina.py`: convierte la pagina del gol de Miguel en la nueva.
Al tocar `cuerpo.py`, los peinados nuevos van AL FINAL de `EST` (el orden cambia el azar de los demas) y hay que subir el `?v=` de `modelo.js` en todas las paginas.

## Ejemplo mas completo: `miguel-helmantico/` (jugada larga, camara baja que gira)
1. `hom.py` alinea los fotogramas y saca el campo limpio; `rot.py` calcula camara y giro de todo el video a la vez con las lineas, los palos y el circulo central, y dibuja las lineas encima para comprobarlo.
2. `rej.py` saca fotogramas con regla; `pos.py` y `rotz.py` pasan los pies a metros.
3. `datos.py` y `pagina.py`, como en el de Adrian (este parte de la pagina de Adrian). Con la camara baja la distancia es imprecisa pero la direccion no: al retocar, mantener la direccion.
Para pegar con la otra pierna, reflejar la plantilla del golpeo (ver `GOL.O` en `pagina.py`).

## `diego-navega/` (camara alta, lineas muy claras, balon por el aire)
- `rot.py` resuelve camara, zoom y giro en dos pasos (primero manda el fondo, luego las lineas). `pos.py` calcula tambien el vuelo del balon con los rayos de cada fotograma.
- Volea: plantilla propia `GOL.R` en `pagina.py`.
- `modelo-b.js`: peinados que solo cargan las paginas que los usan (diego, ruben, marcos, marco, mateo, jaime). `modelo.js` no cambia. Los peinados nuevos van al final de `EST`; si son para `modelo-b.js`, anadirlos tambien a la lista `B_` y subir su `?v=`.

## Gráficos mejorados (1 ene 2027)

- `graficos/mejora.py <pagina base> <salida>` convierte la página de un gol al dibujo nuevo: briznas de césped, luz, desenfoque de cámara, ropa, calidad que baja sola si el móvil va lento. Sirve para los cuatro campos (si la página es la de Navega, cambia además el fondo: niebla, árboles sin hojas y público).
- `graficos/base/*.txt` son las páginas antes de mejorar. Los cambios de jugada (gestos, cámaras, posiciones) se hacen ahí y luego se vuelve a pasar `mejora.py`; después, `modelo.js?v=4` y `modelo-b.js?v=2`.
- `graficos/cuerpo2.py` genera los cuerpos nuevos (`modelo.js`).
- `graficos/grande.py` y `tira.py` hacen fotos de comprobación.
- Golpeos: `gk` gira el cuerpo durante el gesto, `yk` abre la rodilla y el pie que golpea y `ya` orienta el pie de apoyo (volea de costado de Rubén).

## `alejandro-villamayor/` (saque de córner con el área llena; parte de la página base de Diego)
- El vídeo empieza con el balón ya en el aire: `V0=1.3` retrasa el vídeo respecto a la página.
- Recepción de espaldas: se fuerza la orientación en `RUM.O`. Celebración con los brazos arriba: tabla `C_` en `pose`.
- En `J`, la clave `B` es del balón: ningún jugador puede llamarse así.
- `modelo-b.js?v=3`: añade el pelo de Mario.

## `alex-ribert/` (jugada larga, cámara baja y cerca que gira casi 90 grados)
- Con la cámara a 1,4 m la distancia por los pies falla: `en_rayo` coloca al niño en la dirección del vídeo y a una distancia dada (sacada de su altura en píxeles).
- El niño debe llegar a 1 m del balón unos 0,4 s antes de golpear, o la plantilla del golpeo lo arrastra de un salto (comprobar con `salt.py`).
- Portero que se vence hacia su izquierda: bloque `if(k=='K')` de `pagina.py`. `gente.txt`: el público dibujado, para otros campos.

## `oscar-villamayor/` (grabado desde detrás de otra portería, tiro lejano por alto)
- La portería buena es la del fondo; la de delante es de F7 y solo estorba. La cámara sale de los palos, las líneas del área, la media luna y el banderín.
- `datos.py`: `suav` quita el temblor de los pies (recta local con pesos) y el tiro es una parábola ajustada a los píxeles del balón.
- La página empieza en `T0=2.9` del vídeo.
- Mingo juega sin gafas aunque en la foto las lleve: en `caras.py` se cogen solo los ojos y se pintan las cejas.
- `modelo-b.js?v=4`: añade el pelo de Mingo.
