# Reasignación del trabajo y brechas de productividad en Argentina, 1935-1993

> **Qué es esta carpeta.** Es la primera etapa del trabajo (hasta el 2 de diciembre de 2026): los scripts 01 a 12, en R, con sus datos y sus resultados. De acá salen las secciones 4 y 5 del trabajo y las tablas A1 a A8. Los scripts 13 en adelante, en Python, están en la carpeta `codigo/` de la raíz del repositorio; donde una cifra difiera, vale la del trabajo final.
>
> **Cómo se corre.** Con esta carpeta (`R_scripts_01_a_12/`) como directorio de trabajo, en orden.
>
> **Datos externos.** La Penn World Table 10.0 (`datos/pwt100.xlsx`) y la Maddison Project Database 2023 (`datos/mpd2023.xlsx`) van incluidas; las dos se distribuyen con licencia Creative Commons Atribución 4.0. La GGDC 10-Sector Database y la base NBER-CES no van: las descargan los scripts 1 y 3. La BIICA se baja a mano (paso 2).

Código y datos del trabajo final de Macro III (MAE, UCEMA, primavera 2026). Autor: Mauricio Davidovich.

## Cómo reproducir los resultados

1. Instalar R y los paquetes `readxl` y `ggplot2`.
2. Descargar la BIICA desde https://www.unsam.edu.ar/escuelas/eeyn/centros/palp/base.php y guardarla como `datos/BIICA.xlsx`.
3. Con la carpeta del proyecto como directorio de trabajo, correr en orden los scripts de `codigo/`. Los demás datos se descargan solos.

| Script | Qué hace | Salidas |
|---|---|---|
| `01_descomposicion.R` | Descomposición del crecimiento de la productividad laboral entre sectores (Argentina, España, Italia) y dispersión entre sectores | Tablas 1 a 3, figuras 1 a 3 y A1 |
| `02_ramas_industriales.R` | Dispersión del valor agregado por ocupado entre 79 ramas industriales, censos de 1914 a 2003 | Tablas 4 y 5, figura 4 |
| `03_ajuste_intensidad_capital.R` | Brechas entre 22 divisiones corregidas por intensidad de capital | Tablas 6 y 7, figura 5 |
| `04_proteccion_y_brechas.R` | Regresión de las brechas entre ramas sobre la protección nominal de 1969 | Tabla 8, figura 6 |
| `05_contabilidad_crecimiento.R` | Contabilidad del crecimiento: capital, capital humano y PTF | Tablas 9 y 9b |
| `06_dentro_de_las_divisiones_1993.R` | Brechas dentro de cada división, entre tamaños de establecimiento, 1993 | Tablas 10 y 11, figura 7 |
| `07_serie_1973_1984_1993.R` | La misma medida dentro de las divisiones en 1973, 1984 y 1993 | Tablas 12 y 13, figura 8 |
| `08_tamanio_1963_1993.R` | Valor agregado por ocupado según tamaño del establecimiento en toda la industria, 1963, 1973, 1984 y 1993 | Tablas 14, 15 y 16, figura 9 |
| `09_regiones_1946_1963.R` | Brechas entre jurisdicciones dentro de cada grupo de industria en 1946, 1953 y 1963, con trabajo solo y con fuerza motriz como capital; producción por ocupado por jurisdicción en 1963, 1973 y 1984 | Tablas 17 a 20, figura 10 |
| `10_salarios_fuerza_motriz_y_eeuu.R` | Estados Unidos como referencia (valor agregado y salarios por tamaño en 1963, 1967 y 1972); remuneraciones por tamaño en Argentina (1973, 1984, 1993), fuerza motriz (1984) y asalariados (1993); la medida con el trabajo por ocupados y por masa salarial; dos pruebas sobre 1973-1984 | Tablas 21 a 24, figuras 11 y 12 |
| `11_tamanio_de_planta_argentina_eeuu.R` | Ocupados por establecimiento en las ramas de la BIICA (1973) contra las mismas ramas de Estados Unidos (1972); la comparación por división sin talleres; primera mirada a la relación con la protección de 1969 | Tablas 25 a 28, figura 13 |
| `12_talleres_y_establecimientos_por_rama.R` | Peso de los establecimientos chicos y grandes en el empleo, 1935-1993; cómo cambió el empleo entre censos (más establecimientos o establecimientos más grandes); cambio neto de establecimientos por rama y su relación con la protección de 1969; establecimientos y personal por tamaño y división en 1963, 1973 y 1984. Requiere haber corrido el paso 11 | Tablas 29 a 34, figura 14 |

Las tablas y figuras quedan en `resultados/`.

## Datos

| Fuente | Archivo | Cómo se obtiene |
|---|---|---|
| GGDC 10-Sector Database (Timmer, de Vries y de Vries, 2015) | `datos/ggdc10.xlsx` | Lo descarga el script 1 |
| Maddison Project Database 2023 (Bolt y van Zanden, 2024) | `datos/mpd2023.xlsx` | Lo descarga el script 1 |
| BIICA (Kulfas y Salles, 2018), PALP, EEyN-UNSAM | `datos/BIICA.xlsx` | Descarga manual (paso 2) |
| NBER-CES Manufacturing Industry Database (Becker, Gray y Marvakov) | `datos/nberces5818v1_s1987.csv` | Lo descarga el script 3. No se redistribuye en este repositorio |
| Census Establishment Size Distribution Data, 1963, 1967, 1972 (Harvard Dataverse, doi:10.7910/DVN/QAWUV5; U.S. Census of Manufactures) | `datos/eeuu_SIZ63MOD.txt`, `eeuu_SIZ67MOD.txt`, `eeuu_SIZ72MOD.txt` | Licencia CC0. Si no están, los descarga el script 10 |
| Correspondencia propia entre las ramas de la BIICA y la SIC de 1972 | `datos/concordancia_biica_sic1972.csv` | Aproximada; con una columna de confianza |
| Penn World Table 10.0 (Feenstra, Inklaar y Timmer, 2015) | `datos/pwt100.xlsx` | Lo descarga el script 5 |
| Balassa (1982), *Development Strategies in Semi-Industrial Economies*, cap. 5, tablas 5.3 y 5.9 | `datos/balassa1982_tabla5_3.csv`, `datos/balassa1982_tabla5_9.csv` | Transcripción propia, incluida |
| Censo industrial de 1946 (Cuarto Censo General de la Nación, tomo III), cuadros 19 a 67 | `datos/censo1946_jurisdiccion_grupo.csv` | Transcripción propia, incluida |
| Censo industrial de 1954 (datos de 1953), cifras generales por grupos de industria de cada jurisdicción | `datos/censo1954_jurisdiccion_grupo.csv` | Transcripción propia, incluida |
| Censo Nacional Económico 1963/64, resultados generales, cuadro 3 | `datos/cne1963_jurisdiccion_agrupacion.csv` | Transcripción propia, incluida |
| Censo Nacional Económico 1985, cuadro 5 (jurisdicciones, 1973 y 1984) | `datos/cne1985_cuadro5_jurisdicciones_1973_1984.csv` | Transcripción propia, incluida |
| Censo Nacional Económico 1963/64 (INDEC), industria manufacturera, cuadros 1, 5 y 14 | `datos/cne1963_escala_ocupacion.csv`, `datos/cne1963_cuadro1_total_pais.csv` | Transcripción propia, incluida |
| Censos industriales de 1935 y 1946, obreros por escala | `datos/censos1935_1946_obreros_por_escala.csv` | Transcripción propia, incluida |
| Censo Nacional Económico 1974 (INDEC), total del país, industria, cuadros 2 c) y 3 e) | `datos/cne1974_division_tamanio.csv` | Transcripción propia, incluida |
| Censo Nacional Económico 1985 (INDEC), industria manufacturera, cuadro 6 | `datos/cne1985_cuadro6_division_tamanio.csv` | Transcripción propia, incluida |
| Censo Nacional Económico 1994 (INDEC), industria manufacturera, cuadro 3 | `datos/cne1994_cuadro3_division_tamanio.csv` | Transcripción propia, incluida |
| Correspondencia entre ramas de la BIICA y sectores de Balassa | `datos/concordancia_biica_balassa.csv` | Elaboración propia, incluida |

## Notas sobre las transcripciones

- **Balassa, tabla 5.9:** tomada del texto reconocido del PDF del Banco Mundial y cotejada contra la imagen de la página.
- **CNE 1994, cuadro 3:** obtenida por reconocimiento óptico del PDF de la biblioteca del INDEC (`codigo/extraccion_cne1994/`, en Python). Cada fila se verificó con las identidades contables del cuadro y con el total de la división. Las celdas que no pasaron la verificación quedaron vacías (`verificado = 0`), y el script 6 usa solo las 15 divisiones completas.
- **Censo industrial de 1946, por jurisdicción y grupo:** 25 jurisdicciones por 16 grupos de industria, con establecimientos, empleados, obreros, fuerza motriz y valor agregado (`codigo/extraccion_censo1946/`). Dos lecturas combinadas y 50 celdas corregidas leyendo la imagen de la página. Los grupos suman el total de cada jurisdicción y las jurisdicciones suman exactamente los totales del país impresos en el censo.
- **Censo industrial de 1954, por jurisdicción y grupo:** PDF `1c1954t3.pdf` de la biblioteca del INDEC, páginas 63 a 126 (`codigo/extraccion_censo1954/`). Mismos 16 grupos y mismas variables que 1946, con datos de 1953. Impreso a máquina de escribir: se leyó con un lector de formas entrenado con los dígitos del propio volumen, más varias lecturas ópticas. Los 16 grupos suman el total manufacturero de cada jurisdicción en las seis variables; la suma de las jurisdicciones difiere de los totales del país en 14 establecimientos de 148.371 y en 320 de 38.698.537 de valor agregado. 38 filas tienen alguna celda corregida (columna `correccion`). Aviso: el censo de 1954 pasa a «Varios» los grupos con pocos establecimientos de cada jurisdicción, de modo que tabaco, petróleo y varios no son comparables con 1946; el script 9 muestra los resultados con y sin esos grupos.
- **CNE 1963/64, por jurisdicción y agrupación:** PDF `1c1963_2.pdf` (resultados generales), cuadro 3, páginas 19 a 72 (`codigo/extraccion_cne1963_jurisdiccion/`): 24 jurisdicciones, más los partidos del Gran Buenos Aires, el resto de Buenos Aires y el total del país, por 20 agrupaciones de la CIIU. Variables: establecimientos, personal y obreros al 30-4-1964, fuerza motriz, y establecimientos, horas obrero, sueldos, combustibles, materia prima y productos elaborados de 1963. Lectura con el lector de formas y 104 celdas corregidas leyendo la imagen. Controles: cada columna suma el total impreso de su jurisdicción; Buenos Aires es igual a Gran Buenos Aires más el resto en todas las celdas; y la suma de las jurisdicciones da el total del país de cada agrupación. Queda una diferencia de 500 en 146.712.289 en el total de sueldos. Avisos: (1) no hay valor agregado: el script 9 usa productos elaborados menos materia prima menos combustibles, que supera al valor agregado censal en 10 % en el total del país; (2) las celdas con uno o dos establecimientos están reservadas (38 filas, `dato_reservado = 1`) y en varias provincias su contenido está sumado en la agrupación 39; (3) el personal es del 30-4-1964, con mucha estacionalidad: las horas por obrero van de unas 1.000 en la alimentación de Mendoza a más de 3.000 en la de Tucumán, por eso el script 9 arma un equivalente anual con las horas de 1963; (4) dos cifras tienen un dígito dudoso (sueldos de Tierra del Fuego, total; productos de Santa Cruz, agrupación 35); (5) el total de establecimientos del volumen (143.057) difiere levemente del de la cuarta parte del censo (142.951).
- **CNE 1985, cuadro 5:** PDF `1c1985_2.pdf`, página 15. Personal remunerado y porcentaje del valor de producción por jurisdicción, 1973 y 1984. El personal suma exactamente los totales impresos (1.133.788 y 1.175.601). El porcentaje viene con un decimal.
- **CNE 1963/64, cuadros 5 y 14:** PDF `1c1963_6.pdf` (páginas 157, 158 y 273) y `1c1963_5.pdf` (páginas 29 y 75) de la biblioteca del INDEC (`codigo/extraccion_cne1963/`). Son tres regiones (Capital Federal, partidos del Gran Buenos Aires y resto del país) por 22 escalas de ocupación, copiadas de la imagen de la página. Cada columna suma exactamente el total impreso de su región y las tres regiones suman el total del país. Tres avisos: (1) la publicación identifica las escalas con un código y no trae la leyenda, que está en un volumen aparte que no encontré; los límites se infirieron del promedio de ocupados por establecimiento de cada código; (2) los cuadros cubren la clase C, que reúne el 96 % del personal; las clases A y B (una o dos personas, sin fuerza motriz) solo tienen valor de producción; (3) el cuadro de valor agregado tiene 130.402 establecimientos y el de personal 142.951, porque los que empezaron a funcionar en 1964 no informaron datos de 1963; el script 8 ajusta el personal por esa diferencia y muestra también el resultado sin ajustar. El censo de 1963 no cruza tamaño con rama.
- **Censos de 1935 y 1946, obreros por escala:** cuadros del texto introductorio de cada censo. Los obreros de las escalas suman el total impreso (471.227 y 938.387). Cuentan obreros y no personal total, de modo que no son estrictamente comparables con los censos posteriores.
- **CNE 1974, cuadros 2 c) y 3 e):** PDF `1c1974_1.pdf` de la biblioteca del INDEC, páginas 123 a 134 y 161 a 164 (`codigo/extraccion_cne1974/`). El valor agregado sale del cuadro por escala y agrupación, y el personal del cuadro por división y escala. Las filas se verificaron con las identidades del cuadro y con los totales: el personal suma 1.525.257 (el total nacional es 1.525.221) y el valor agregado, 99,7 % del total. Los ocupados de las escalas bajo secreto estadístico (17.219 en cuatro divisiones) se asignaron a la clase de más de 100 ocupados.
- **CNE 1985, cuadro 6:** PDF `1c1985_2.pdf`, páginas 16 a 21 (`codigo/extraccion_cne1985/`). Cada división suma exactamente sus cinco escalas y las divisiones suman el total general en todas las variables usadas. Veintinueve filas tienen alguna celda corregida leyendo la imagen de la página; están marcadas en la última columna.
- **Correspondencias:** la que vincula la clasificación de Estados Unidos (SIC 1987) con las divisiones de la CIIU Rev. 3 está escrita en los scripts 3 y 6; la que vincula las ramas de la BIICA con los sectores de Balassa está en `datos/`. Las dos son aproximaciones propias.
