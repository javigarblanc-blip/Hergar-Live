# Taller del gol en 3D
El visor no usa esta carpeta: son las herramientas para preparar cada gol (se ejecutan aparte).
- `fit.py`: con las líneas del campo y los palos marcados en varios fotogramas, calcula la cámara y pasa los pies de cada niño a metros.
- `mk.py`: suaviza las posiciones y saca `DATOS` (cada 0,1 s) para la página del gol.
- `caras.py`: saca las facciones de la foto de cada niño (valores puestos a mano por foto).
- `cuerpo.py`: genera `modelo.js` (cuerpo, ropa, cabeza y peinados). Cada peinado nuevo se añade en `EST`.
- `pose.js`: movimiento y golpeos (`GOL`); es el mismo código que va dentro de la página.
La página de cada gol (`../AAAA-MM-DD-goleador/index.html`) es la fuente: se copia y se cambian DATOS, jugadores (`J`), golpeos, cámaras y rótulos.
