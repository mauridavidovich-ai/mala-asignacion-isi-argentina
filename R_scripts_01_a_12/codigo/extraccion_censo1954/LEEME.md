# Censo industrial de 1954: jurisdicción por grupo de industria

Fuente: `1c1954t3.pdf` (biblioteca del INDEC), páginas 63 a 126; total del país en las páginas 26 a 29.

Orden de los pasos (Python 3, tesseract 5, OpenCV):

1. `ocr54.py`, `ocr54b.py`, `ocr54e.py`: imágenes a 300 puntos por pulgada, líneas del cuadro y varias lecturas ópticas por columna.
2. `lab54.py`: lee la columna de nombres de grupo.
3. `glifos.py` y `g54.py`: lector de formas entrenado con los dígitos del propio volumen (el 4 de la máquina de escribir confunde a la lectura óptica general).
4. `t54c.py`: arma candidatos por celda y ubica cada fila por el nombre del grupo.
5. `res54b.py`: elige por identidades contables y sumas; `ov54.json` tiene las celdas corregidas leyendo la imagen.
6. `nat54.py` (totales del país) y `f54.py` (exporta `datos/censo1954_jurisdiccion_grupo.csv` y controla).
