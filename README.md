# ¿Dónde estuvo la mala asignación del trabajo en la Argentina de la sustitución de importaciones?

Código y datos del trabajo final de Macroeconomía III (Maestría en Economía, UCEMA, 2026). Autor: Mauricio Davidovich.

## Qué hay en cada carpeta

| Carpeta o archivo | Contenido |
|---|---|
| `paper.md` | Texto del trabajo. De acá salen el Word, el PDF y el LaTeX |
| `armar.py`, `generar.sh` | Arman `paper.md` y generan las tres salidas (pandoc y xelatex) |
| `codigo/` | Scripts numerados en el orden en que se usan en el trabajo |
| `codigo_R/` | Versiones en R de los scripts 30 y 34 |
| `R_scripts_01_a_12/` | Primera etapa del trabajo, en R: los scripts 01 a 12 con sus datos, sus resultados (tablas 1 a 34 y figuras 1 a 14) y los programas con que se transcribieron los censos. Tiene su propio `README.md` |
| `datos/` | Cuadros transcriptos de los censos y de las demás fuentes, en CSV |
| `resultados/` | Salida de cada script, en CSV |
| `figuras/` | Figuras del cuerpo y del apéndice |

## Cómo se corre

Cada script dice en su encabezado qué archivos recibe y en qué orden. Ejemplo:

```
python codigo/30_brecha_por_division_1973_1993_y_proteccion.py datos/cne1974_division_tamanio.csv datos/cne1985_cuadro6_division_tamanio.csv datos/cne1994_cuadro3_division_tamanio.csv resultados/apertura_1976_1981/brecha_por_tamanio_por_division_1973_1984.csv resultados/apertura_1984_1993
```

Python 3 con numpy y pandas; los scripts de figuras usan matplotlib, los que leen la BIICA, openpyxl, y el modelo (36), scipy. El modelo tarda alrededor de medio minuto:

```
python codigo/36_modelo_prima_salarial_y_freno_por_censo.py resultados/modelo
python codigo/37_figura_del_modelo.py resultados/modelo/modelo_prima_y_freno_implicitos_por_censo.csv figuras/figura3_modelo_prima_y_freno.png
```
 R 4 sin paquetes adicionales para los scripts de `codigo_R/`. Los scripts 01 a 12 usan `readxl` y `ggplot2`, y descargan solos la GGDC 10-Sector Database, la Maddison Project Database, la Penn World Table y la base NBER-CES si no están en `R_scripts_01_a_12/datos/`; la BIICA se baja a mano y se guarda como `R_scripts_01_a_12/datos/BIICA.xlsx`.

## Scripts

| Script | Qué hace | Dónde se usa |
|---|---|---|
| 01 a 12 (R) | Descomposición del crecimiento entre sectores, brechas entre ramas, ajuste por intensidad de capital, protección y brechas, contabilidad del crecimiento, brechas dentro de las divisiones, por tamaño y entre regiones, comparación con Estados Unidos y establecimientos por rama. Están en `R_scripts_01_a_12/codigo/` y se corren con `R_scripts_01_a_12/` como directorio de trabajo; su `README.md` detalla cada script, sus datos y sus salidas | Secciones 4 y 5, tablas A1 a A8 y los valores de las figuras 1 y 2 |
| 04 (réplica en Python) | Regresión de la brecha entre ramas sobre la protección de 1969 | Tabla A6 |
| 13, 14, `tamanio_dispersion.py`, `us_parse.py` | Tamaño de los establecimientos y dispersión por tamaño, Argentina y Estados Unidos | Figuras 2 y A1, tabla A5 |
| 15 | Establecimientos por año de fundación | Figura A2 |
| 16 | Figuras 1 y 2 del cuerpo y figura A3 | Figuras 1, 2 y A3 |
| 17, 18 | Extensión a 2003 y cambios entre censos según la protección | Tablas A7 y A8 |
| 19, 20 | Entrada de talleres de 1946-1953, cierre de importaciones e insumos importados | Tablas A9 y A10 |
| 21 | Brecha por división y aranceles de 1976-1977 | Tabla A12 |
| 22, 23 | Capital y dependencia de financiamiento por tamaño, 1973 | Tablas A11 y A12 |
| 24, 25 | Importaciones durante la guerra y crédito del Banco Industrial | Tabla A12 |
| 26 | Participación del salario por tamaño, 1973 | Tabla A11 |
| 27 | Crecimiento de las camadas de fundación | Tablas A13 y A14 |
| 28 | Estados Unidos en 1972 y ganancia de 1973 con la prima de Estados Unidos | Tabla A16 |
| 29 | Salarios por grupo y por rama, 1935-1973 | Tabla A17 |
| 30 | Brecha por división, 1973-1993, y protección previa | Tabla A18 |
| 31 | Subcontratación (pagos a terceros), 1973 y 1984 | Tabla A19 |
| 32 | Exportaciones por rama, 1973 | Tabla A20 |
| 33 | Prima salarial por tamaño, 1973-1993, e insumos importados | Texto de la sección de la tabla A18 |
| 34 | Controles de 1993: producción por ocupado y empleo por tamaño | Texto de la sección de la tabla A18 |
| 35 | El capital entre industrias en 1973: fuerza motriz y energía frente a Estados Unidos | Tabla A21 |
| 36 | Modelo de tamaño de establecimiento con prima salarial por tamaño y freno al crecimiento: calibración con Estados Unidos y ejercicio por censo | Sección 6, tablas A22 a A25 |
| 37 | Figura del modelo | Figura 3 |
| 38 | Escalas finas de 1973: búsqueda de la marca de un tope de tamaño. Lee el cuadro por rama y escala y el cuadro 3 i) (`datos/cne1974_cuadro3i_establecimientos_y_personal_por_escala.csv`), que tiene completa la cantidad de establecimientos por escala | Último párrafo del apéndice |
| 39 | El modelo con ocho valores del parámetro de escala y comparación con los valores de la literatura (usa las funciones del 36; tarda unos cuatro minutos) | Tabla A26 |
| 40 | Producto por ocupado según el tamaño, Argentina (1963-1973) y Japón (1955-1962) | Tabla A27 |
| 41 | Camadas del censo de 1994 por año de inicio y proporción de los establecimientos de 1954 que perduran | Tabla A28 |
| 42 | Cobertura del censo de 1954 frente al de 1950: establecimientos anteriores a 1951 que el censo de 1950 no contó | Tabla A29 |
| 43 | Ganancia de 1973 con cinco clases, quince escalas y escalas dentro de cada rama | Tabla A30 |
| 44 | Gráfico de motivación del posteo de Substack: crecimiento del producto por ocupado de 1954-1974 y sus componentes, con los valores de la tabla A2 | Posteo (no está en el paper); `figuras/figura_posteo_crecimiento_y_sus_componentes.png` |

La tabla A15 se calcula a mano a partir de la tabla 90 de Díaz Alejandro (1970); la cuenta está en la nota de la tabla. Los scripts que transcriben los censos de 1935 a 1954 todavía no están en el paquete.

## Estado de la versión en R

Pasados y comprobados contra la salida de Python (misma cifra al cuarto decimal): 30 y 34. En el 34 se corrigió después, en las dos versiones, el total de puestos de 1993 (1.009.483); la de R no se volvió a correr tras ese cambio. Falta pasar del 13 al 29, del 31 al 33, del 35 al 43 y la réplica del 04.

## Fuentes de los datos

| Archivo de `datos/` | Fuente |
|---|---|
| `censo1935_cuadro3_rubros.csv`, `censo1946_cuadro3_ramas.csv`, `censos_grupos_de_industria_1935_1954.csv` | Censos industriales de 1935, 1946, 1950 y 1954 (INDEC) |
| `cne1974_division_tamanio.csv`, `cne1974_cuadro1l_escalas_controladas.csv`, `cne1974_cuadro6c_pagos_a_terceros_por_escala.csv`, `cne1974_cuadro12a_ventas_y_exportaciones_por_rama.csv` | Censo Nacional Económico 1974 (INDEC), cuadros 2 c), 3 e), 1 l), 6 c) y 12 a) |
| `cne1963_escala_ocupacion.csv` | Censo Nacional Económico 1964 (INDEC), cuadros 5 y 14 |
| `japon_kaneda1980_tabla11_valor_agregado_por_trabajador.csv` | Kaneda (1980), tabla 11, p. 60, controlada contra la imagen |
| `cne1985_cuadro6_division_tamanio.csv` | Censo Nacional Económico 1985 (INDEC), cuadro 6 |
| `cne1994_cuadro3_division_tamanio.csv` | Censo Nacional Económico 1994 (INDEC), tomo 5, cuadro 3 |
| `cne1994_cuadro3_total_por_tamanio_del_local.csv` | Censo Nacional Económico 1994 (INDEC), tomo 5, cuadro 3, total del país por tamaño del local |
| `cne1994_cuadro8_industria_por_anio_de_iniciacion.csv` | Censo Nacional Económico 1994 (INDEC), serie C n.º 1, cuadro 8 |
| `censos_1935_1946_1954_anio_fundacion.csv`, `censos_industriales_1946_1954_totales.csv` | Censos industriales de 1935, 1946 y 1954 (INDEC), cuadros de antigüedad y totales |
| `eeuu_census_of_manufactures_1972_industria_tamanio.txt` | U.S. Bureau of the Census, Census of Manufactures 1972 (Harvard Dataverse, https://doi.org/10.7910/DVN/QAWUV5) |
| `nberces_s1987.csv` | NBER-CES Manufacturing Industry Database (Becker, Gray y Marvakov, 2021), versión SIC de 1987 |
| `balassa1982_tabla5_9.csv`, `concordancia_biica_balassa.csv` | Berlinski y Schydlowsky (1982), tabla 5.9, y concordancia propia con la BIICA |
| `cepal1958_importaciones_1946_1955.csv`, `cepal1959_matriz_1950_sectores_industriales.csv`, `cepal1959_produccion_por_rama.csv` | CEPAL (1958, 1959), *El desarrollo económico de la Argentina* |

La BIICA (Kulfas y Salles, 2018) se baja de https://www.unsam.edu.ar/escuelas/eeyn/centros/palp/BIICA.xlsx y no se redistribuye acá. Los tomos de los censos están en https://biblioteca.indec.gob.ar.

Los cuadros de los censos se transcribieron de los tomos escaneados con lectura óptica y control por sumas; las celdas corregidas a mano están marcadas en cada archivo.

## Uso de inteligencia artificial

Se usó Claude (Anthropic) para buscar fuentes, transcribir y controlar los cuadros, escribir el código y programar y resolver el modelo. Ver la nota al pie del título del trabajo.
