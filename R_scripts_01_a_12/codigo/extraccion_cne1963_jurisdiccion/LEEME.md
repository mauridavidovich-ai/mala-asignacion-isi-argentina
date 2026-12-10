# Censo económico 1963/64: jurisdicción por agrupación (resultados generales, cuadro 3)

Fuente: `1c1963_2.pdf` (biblioteca del INDEC), páginas 19 a 72, una doble página por jurisdicción.

Orden de los pasos (Python 3, tesseract 5, OpenCV):

1. `r63.py`: líneas verticales del cuadro y lectura óptica base (sirve para entrenar el lector).
2. `g63.py`: entrena el lector de formas con los dígitos del propio volumen (`glifos.py`).
3. `g63c.py`: lectura número por número, con fondo normalizado y asignación de columnas por las líneas del cuadro.
4. `t63b.py`: ubica las filas (códigos 20 a 39 de la página derecha) y arma el cuadro.
5. `res63c.py`: aplica las correcciones de `ov63.json` y controla que cada columna sume su total.
6. `chk63.py`: Buenos Aires = Gran Buenos Aires + resto; total del país = suma de jurisdicciones.
7. `seg63.py`: segunda lectura independiente de las columnas con celdas reservadas.
8. `ver63.py`, `verf63.py`, `verc63.py`: arman imágenes para comparar lo leído con la página.
9. `f63.py`: exporta `datos/cne1963_jurisdiccion_agrupacion.csv`.
