# Extracción del censo industrial de 1946, por jurisdicción y grupo de industria

Fuente: Cuarto Censo General de la Nación, tomo III, Censo Industrial de 1946 (PDF de 242 páginas), cuadros 19 a 67 impares: «Cifras generales clasificadas por grupos de industria», uno por jurisdicción (páginas 73 a 102 del PDF).

Pasos (Python, con `pdftotext`, `pdftoppm` y `tesseract`):

1. `p46.py` lee la capa de texto del PDF con la posición de cada palabra y arma las filas de cada cuadro.
2. `ocrnum.py` hace una segunda lectura óptica de la imagen de cada página con cuatro configuraciones.
3. `c46.py` junta las dos lecturas por celda y elige la combinación que cumple la identidad del valor agregado (producción menos materias primas, combustibles y electricidad) y la suma de los 16 grupos contra la fila «Industrias manufactureras».
4. `f46.py` aplica 50 correcciones leídas en la imagen de la página (marcadas en la última columna del archivo) y escribe `datos/censo1946_jurisdiccion_grupo.csv`.

Control final: en las 25 jurisdicciones, los 16 grupos suman la fila de industrias manufactureras en las seis variables, y la suma de las jurisdicciones coincide con el total del país impreso en el censo: 84.895 establecimientos, 124.000 empleados, 899.032 obreros, 703.776 HP en motores primarios, 1.014.390 HP en motores eléctricos a corriente comprada y 6.991.687 miles de m$n de valor agregado.

Dos diferencias con lo impreso, resueltas a favor de la suma de los grupos porque así cierra el total del país: Corrientes, empleados (impreso 518, suma 516) y Río Negro, valor agregado (la fila de manufactureras se leía 26.248; la suma y el total de la jurisdicción dan 26.246).

Los scripts usan rutas de la carpeta de trabajo original; hay que ajustarlas para volver a correrlos.
