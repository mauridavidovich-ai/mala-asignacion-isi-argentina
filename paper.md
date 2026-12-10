---
title: "¿Dónde estuvo la mala asignación del trabajo en la Argentina de la sustitución de importaciones? Sectores, ramas, regiones y tamaños de establecimiento, 1935-1993^[Uso de inteligencia artificial: se usó Claude (Anthropic) para buscar fuentes, transcribir y controlar los cuadros de los censos, escribir el código en R y en Python, programar y resolver el modelo, resumir la bibliografía y revisar la redacción. La pregunta, la interpretación de los resultados y las conclusiones son del autor. El código y los datos están en el repositorio del trabajo: <https://github.com/mauridavidovich-ai/mala-asignacion-isi-argentina>.]"
author: "Mauricio Davidovich"
date: "Macroeconomía III, Maestría en Economía, UCEMA. Diciembre de 2026"
abstract: "Entre 1950 y 1974 la productividad laboral argentina creció 1,6 % por año, contra más de 5 % en España e Italia, con un aporte del capital similar. Este trabajo pregunta en qué nivel estuvo la mala asignación del trabajo durante la sustitución de importaciones y con qué distorsiones es compatible. Con cuadros transcriptos de los censos de 1935 a 1994 aplica una versión para datos agrupados de la medida de Hsieh y Klenow (2009). Entre sectores no hay brecha; entre ramas y entre regiones la ganancia de igualar el producto marginal del trabajo es de 2 % a 5 % del producto industrial; entre establecimientos chicos y grandes, de 6 % a 16 %, contra menos de 1 % en Estados Unidos. La brecha está dentro de las ramas y acompaña al salario, no a la protección, al capital por ocupado ni a la dependencia de crédito. Un modelo de tamaño de establecimiento calibrado con Estados Unidos predice, a partir del reparto del empleo y sin usar datos de salarios, una prima salarial por tamaño de 0,16 a 0,19 en 1973 y de 0,23 en 1984; la medida en los censos es 0,16 y 0,23. El modelo interpreta además el estancamiento del estrato medio entre 1946 y 1963 como un freno al crecimiento de los establecimientos, para el que falta una medida independiente. El trabajo identifica así con qué distorsiones son compatibles los datos y con cuáles no. La ganancia medida es un efecto de nivel, de unos cuatro años de la diferencia de crecimiento con España e Italia: el costo mayor parece dinámico."
lang: es
fontsize: 11pt
linestretch: 1.5
geometry: margin=2.5cm
papersize: a4
---

# 1. Introducción

Entre 1950 y 1974, en pleno período de sustitución de importaciones, la productividad laboral argentina creció 1,6 % por año; en España y en Italia, 5,4 % y 5,3 %. En 1950 el producto por habitante argentino era 2,3 veces el español y 1,4 veces el italiano; en 1974 era 7 % mayor que el español y 25 % menor que el italiano (tablas A1 y A2). La brecha no se explica por la inversión: en 1954-1974 el capital aportó 2,0 puntos por año en Argentina, 2,1 en España y 2,4 en Italia, y la productividad total de los factores, 0,1 % contra 3,1 % y 2,7 %. No es un rasgo exclusivo de la Argentina: Easterly y Fischer (1995) explican la desaceleración soviética de 1950-1987 por el rendimiento decreciente de un capital que crecía más rápido que el producto.

Si el problema fue de eficiencia, la pregunta es dónde se perdió. Si el trabajo rinde más en unas actividades que en otras, moverlo aumenta el producto sin sumar recursos (Restuccia y Rogerson, 2017). Este trabajo pregunta en qué nivel estuvo la mala asignación del trabajo durante la sustitución de importaciones: entre sectores, entre ramas de la industria, entre regiones o entre establecimientos de distinto tamaño. La hipótesis de partida era que estaría entre sectores y entre ramas, porque la política gravaba al agro y protegía de manera desigual a las industrias.

La respuesta preliminar es otra. Entre sectores no hay una brecha que explicar, y entre ramas y entre regiones igualar el producto marginal del trabajo habría sumado entre 2 % y 5 % del producto industrial. Entre establecimientos chicos y grandes la ganancia va de 6 % en 1963 a 16 % en 1984, contra menos de 1 % en Estados Unidos. La brecha está dentro de las ramas: en 1973, en nueve de cada diez, el valor agregado por ocupado sube con el tamaño.

El trabajo realiza tres contribuciones. La primera es de medición: transcribe los cuadros por rama, jurisdicción y tamaño de los censos de 1935 a 1994 y les aplica una misma medida. La segunda es de contraste: confronta cinco explicaciones de la brecha por tamaño con los mismos datos, y la única que estos respaldan es un costo laboral que sube con el tamaño. La tercera es un modelo de tamaño de establecimiento, calibrado con Estados Unidos, que incorpora ese costo y un freno al crecimiento de los establecimientos medianos. A partir del reparto del empleo de cada censo, y sin usar datos de salarios, el modelo predice la prima salarial que miden los censos de 1974 y 1985 con un error que no supera las cuatro centésimas. El trabajo identifica con qué distorsiones son compatibles los datos y con cuáles no: algunas explicaciones tradicionales, como la protección o la dependencia de crédito de cada rama, no encuentran respaldo.

# 2. Antecedentes

La literatura sobre mala asignación parte de que, sin distorsiones, el valor del producto marginal de cada factor se iguala entre productores, y de que la dispersión observada indica cuánto producto se pierde (Restuccia y Rogerson, 2017). Hsieh y Klenow (2009) calculan con esa idea ganancias de 30 % a 50 % en China y de 40 % a 60 % en India, donde además el producto marginal sube con el tamaño de la planta y las plantas crecen poco con la edad (Hsieh y Klenow, 2014). La convivencia de muchos establecimientos muy chicos con pocas plantas grandes se atribuye a mercados chicos y falta de crédito (Tybout, 2000; Midrigan y Xu, 2014) o a costos que crecen con el tamaño: en Guner, Ventura y Xu (2008), sobre el modelo de Lucas (1978), un costo laboral mayor para las firmas grandes reduce su tamaño y eleva su producto por trabajador. Para la Argentina, Neumeyer y Sandleris (2010) obtienen con firmas de 1997-2002 ganancias potenciales de 50 % a 55 %, y Galiani y Porto (2010) encuentran que la protección sostenía una renta compartida con el trabajo. La historia industrial describe la multiplicación de talleres durante el peronismo sobre una estructura que ya era dual en 1935 (Belini, 2014, 2017), y Gatto, Gutman y Yoguel (1988) registran que entre los censos de 1974 y 1985 la productividad de los establecimientos de menos de seis ocupados baja de 32 % a 25 % del promedio. Este trabajo expresa esa brecha como una pérdida de producto, la extiende a 1963 y 1993, la compara con Estados Unidos, contrasta sus explicaciones y las incorpora a un modelo.

# 3. Datos

Para la economía en su conjunto se usan la GGDC 10-Sector Database (Timmer, de Vries y de Vries, 2015), la Penn World Table 10.0 (Feenstra, Inklaar y Timmer, 2015), la Maddison Project Database 2023 (Bolt y van Zanden, 2025) y las series de Our World in Data (2025). Para las ramas industriales, la Base de Información Industrial Censal de la Argentina (Kulfas y Salles, 2018), que homogeneiza los censos de 1935 a 1993 en 79 ramas, con establecimientos, ocupados y valor agregado. No trae salarios ni capital: la participación del salario de cada rama se toma de Estados Unidos (Becker, Gray y Marvakov, 2021), como hacen Hsieh y Klenow, y la protección por rama es la nominal de 1969 de Berlinski y Schydlowsky (1982).

Los niveles de región y de tamaño salen de cuadros de los censos (INDEC, varios años), transcriptos de los tomos escaneados y controlados contra las sumas impresas: jurisdicción por grupo de industria en 1946, 1954 y 1963; escala de ocupación en 1963; división por tamaño en los censos económicos de 1974, 1985 y 1994, con datos de 1973, 1984 y 1993; año de fundación en 1935, 1946 y 1954, y salarios por rama en 1935 y 1946. El censo de 1974 publica además, para cada rama a cinco dígitos, establecimientos, personal, salarios, fuerza motriz y valor agregado en dieciséis escalas de ocupación; las filas que pasan los controles cubren 64 % del personal: el secreto estadístico oculta sobre todo las escalas más grandes, y la lectura óptica perdió algunas filas. El dato por tamaño de 1993 es aproximado: cubre 15 de las 22 divisiones y sus cortes difieren. La referencia es Estados Unidos, con los cuadros por tamaño del Census of Manufactures de 1963, 1967 y 1972 (U.S. Bureau of the Census, s. f.). Para contrastar explicaciones se usan la dependencia de financiamiento externo de Rajan y Zingales (1998), los aranceles de 1976 y 1977 de Nogués (1986), las importaciones y la matriz de insumo-producto de la CEPAL (1958, 1959) y los obreros por tamaño de establecimiento de 1935 a 1954 que compila Díaz Alejandro (1970).

Hay tres límites. Los censos argentinos cuentan todo el personal, incluidos dueños y familiares (los de 1935 y 1946, solo obreros), y el de Estados Unidos cuenta empleados. La cobertura de los talleres más chicos cambia de un censo argentino a otro. Y el valor agregado de 1984 corresponde a un año de inflación muy alta, sobre el que Katz y Kosacoff (1989) piden cautela. La tabla A3 detalla las fuentes.

# 4. Metodología

Entre sectores se usan la descomposición de McMillan y Rodrik (2011) y un índice de Theil (apéndice). Dentro de la industria la medida es la misma en los tres niveles. Cada grupo $i$ (una rama, una jurisdicción o una clase de tamaño) produce $Y_i=A_iK_i^{1-\beta}L_i^{\beta}$ con su capital fijo, de modo que el valor del producto marginal del trabajo es proporcional a $\beta\,Y_i/L_i$. Los bienes de los grupos de una misma industria se combinan con elasticidad de sustitución $\sigma$: $Y=(\sum_i Y_i^{\rho})^{1/\rho}$, con $\rho=(\sigma-1)/\sigma$. Si $w_i$ es la participación del grupo en el valor agregado y $l_i$ su participación en el empleo, entonces $w_i=c_i\,l_i^{\beta\rho}$, donde $c_i$ reúne eficiencia y capital. El reparto del empleo que iguala el producto marginal es $l_i^{*}\propto c_i^{1/(1-\beta\rho)}$, y la ganancia es

$$G=\Big(\sum_i c_i\,(l_i^{*})^{\beta\rho}\Big)^{1/\rho}-1,\qquad c_i=\frac{w_i}{l_i^{\beta\rho}}$$

Entre divisiones, que tienen distinta participación del salario $\beta_i$, se supone una demanda Cobb-Douglas: $l_i^{*}=w_i\beta_i/\sum_j w_j\beta_j$ y $G=\exp\big(\sum_i w_i\beta_i\ln(l_i^{*}/l_i)\big)-1$. Se usan los parámetros de Hsieh y Klenow (2009): $\sigma=3$ y, como $\beta$, la nómina sobre el valor agregado de Estados Unidos multiplicada por 1,5. La medida tiene dos sesgos de signo contrario. Con grupos en lugar de plantas no ve la dispersión que hay dentro de cada grupo: es un piso (tabla A30). Pero si las plantas grandes emplean trabajo más calificado, parte de la brecha es composición: es un techo, que el censo de 1974 permite acotar porque separa al personal por categoría.

Para contrastar explicaciones se usa la variación entre escalas de tamaño dentro de cada rama en 1973. Si cada establecimiento contrata hasta que el valor del producto marginal del trabajo iguala su propio costo laboral, el valor agregado por ocupado sube con el tamaño tanto como el salario, y la participación del salario no cambia. Si las plantas grandes retienen una renta, su participación del salario es menor. Si los talleres no acceden al capital o al crédito, tienen menos capital por ocupado y la brecha es mayor en las ramas que dependen más de financiamiento externo. Si la causa es la protección de cada rama, la brecha es mayor en las más protegidas. Cada predicción se contrasta con una regresión del logaritmo de la variable sobre el logaritmo del tamaño medio de la escala, con efectos fijos de rama, ponderada por personal y con errores agrupados por rama.

# 5. Resultados

Entre sectores no hay una mala asignación que medir: entre 1950 y 1974 el cambio estructural aportó 0,05 puntos por año a la productividad argentina, contra 2,0 en España y 2,3 en Italia, pero la dispersión entre sectores ya era baja en 1950 y no aumentó (tabla A2). Entre divisiones de la industria, la ganancia de igualar el producto marginal pasa de 1,6 % del producto industrial en 1953 a 3,1 % en 1973 y 4,7 % en 1984, y entre jurisdicciones queda entre 2,0 % y 2,4 % de 1946 a 1963 (tabla A4). Desde 1963 las brechas entre ramas no se asocian con la protección de 1969 y sí, en todos los censos, con el tamaño medio de sus establecimientos (tabla A6).

La brecha grande está entre tamaños (figura 1). En 1963 un ocupado de un establecimiento de hasta cinco personas generaba 0,48 veces el valor agregado promedio, y uno de un establecimiento de más de cien, 1,34 veces. En 1973 las cifras son 0,35 y 1,39; en 1984, 0,26 y 1,61. Igualar el producto marginal entre las cinco clases de tamaño habría sumado 5,9 % del producto industrial en 1963, 8,6 % en 1973, 15,6 % en 1984 y 4,0 % en 1993 (tabla A4). Dentro de cada división la ganancia es 5,7 %, 10,7 % y 3,5 % en los tres últimos censos.

![Figura 1. Valor agregado por ocupado según el tamaño del establecimiento, industria manufacturera. Fuente: elaboración propia con datos de los censos económicos de 1963, 1974, 1985 y 1994 (INDEC) y del Census of Manufactures de Estados Unidos de 1972.](figuras/figura1_valor_agregado_por_tamanio.png){width=60%}

En Estados Unidos esa brecha casi no existe: en 1972 el valor agregado por empleado va de 0,97 en los establecimientos más chicos a 1,05 en los de cien o más, y la misma medida da entre 0,3 % y 0,6 % (tabla A5). Una base de talleres de baja productividad no es, sin embargo, exclusiva de la Argentina. En Japón, en 1955, el establecimiento de cuatro a nueve trabajadores producía por trabajador 0,47 del promedio; en 1962, con un crecimiento de entre 9 % y 13 % anual en todos los tamaños, seguía en 0,48 (Kaneda, 1980; tabla A27). El taller japonés acompañó el crecimiento de la planta grande; el argentino pasó de 0,48 a 0,26 del promedio entre 1963 y 1984. La otra diferencia con Estados Unidos es la distribución del tamaño (figuras 2 y A1). En 1973, tres de cada cuatro establecimientos argentinos tenían hasta cinco ocupados, y los de hasta diez reunían 22 % del empleo industrial; en Estados Unidos, 3 %. Las plantas grandes no eran más chicas: ocupaban 365 personas en promedio, contra 394.

![Figura 2. Tamaño de los establecimientos industriales, Argentina (censos de 1935 a 1993) y Estados Unidos (1963, 1967 y 1972). Argentina cuenta todo el personal ocupado, y obreros en 1935 y 1946; Estados Unidos, empleados, con cortes en 9 y 100. Fuente: elaboración propia con datos de la BIICA (Kulfas y Salles, 2018), los censos industriales y económicos (INDEC) y el Census of Manufactures.](figuras/figura2_tamanio_argentina_eeuu.png){width=80%}

Esa estructura no cambió en medio siglo: entre 1935 y 1973 el empleo industrial se multiplicó por 3,3 y la cantidad de establecimientos por 3,4 (figura A3). Mutó, en cambio, la fuente del crecimiento del empleo. Entre 1935 y 1946 el aumento de los obreros se repartió entre todos los tamaños: 41 % en establecimientos de hasta 50, 35 % en los de 51 a 500 y 24 % en los de más de 500. Entre 1946 y 1954 las proporciones fueron 50 %, 3 % y 46 %: la industria creció por los dos extremos y el estrato medio se estancó (tabla A15). Los que entraban eran además más chicos: unos seis obreros por establecimiento nuevo hasta 1946, y 2,3 en los fundados en 1951-1953. De una punta a la otra del período pocos perduraron: las unidades de 1993 iniciadas hasta 1955 equivalen a 2 % de los establecimientos del censo de 1954, y cuatro de cada cinco se iniciaron después de 1975 (tabla A28).

La brecha está dentro de las ramas. El censo de 1974 permite medirla en 128 ramas a cinco dígitos: en 89 % el valor agregado por ocupado sube con el tamaño, con una elasticidad media de 0,18. Y no acompaña a tres de las explicaciones (tabla A12). No es mayor en las ramas más protegidas: el coeficiente de la protección de 1969 es −0,005 (error estándar de 0,04). No es mayor en las que dependen más de financiamiento externo: 0,02 (0,06). Y no viene con más capital: dentro de la rama, la fuerza motriz por ocupado no sube con el tamaño (elasticidad de −0,06; error de 0,02).

Lo que sí sube con el tamaño es el salario (tabla A11). Entre los establecimientos de once y más ocupados, la elasticidad del valor agregado por ocupado es 0,16 y la del salario por remunerado, 0,16; la participación del salario en el valor agregado no cambia (0,01, con un error de 0,04). En Estados Unidos, dentro de 449 industrias, las mismas elasticidades son 0,05 y 0,06 (tabla A16). De los 42 puntos de prima salarial de las plantas de más de cien, solo 4 son composición del personal. Por eso la ganancia por tamaño es un techo: si se descuenta como calificación la prima por tamaño que también existe en Estados Unidos, la de 1973 baja de 8,6 % a 5,0 %; si toda la prima salarial fuera calificación no observada, a 2,9 %.

# 6. Un modelo con dos distorsiones

Los resultados dejan dos distorsiones: un costo laboral que sube con el tamaño, documentado para los salarios de 1973, y un freno al crecimiento de los establecimientos medianos, que sugiere el estancamiento del estrato de 51 a 500 obreros desde 1946. Para cuantificar cada una se las incorpora a un modelo de tamaño de establecimiento como el de Lucas (1978), con políticas que dependen del tamaño como en Guner, Ventura y Xu (2008).

Cada persona tiene una capacidad de gestión $z$, con distribución de Pareto, y elige entre emplearse por el salario base $w$ o dirigir un establecimiento que produce $y=z^{1-\gamma}L^{\gamma}$, donde $L$ cuenta al dueño, que también trabaja. El parámetro $\gamma$ no se estima: se toma de la calibración de Guner, Ventura y Xu (2008) para Estados Unidos, que en un modelo sin capital equivale a 0,71 (apéndice). La primera distorsión es una prima salarial: un establecimiento de más de once personas paga a cada asalariado $w\,(L/11)^{\omega}$. La segunda es un freno: una proporción $\phi$ de los establecimientos no puede pasar de 50 personas, salvo los de mayor capacidad. El salario base iguala la oferta y la demanda de trabajo.

La distribución de capacidades se calibra con Estados Unidos en 1972: con la prima salarial medida allí (0,058) y sin freno, el modelo reproduce el reparto del empleo entre cuatro estratos de tamaño y los 58 empleados por establecimiento (tabla A22). Ningún dato argentino entra en la calibración. Después, para cada censo argentino se buscan la prima $\omega$ y la proporción frenada $\phi$ que reproducen el reparto del empleo entre establecimientos de hasta 50, de 51 a 500 y de más de 500 personas. Con dos parámetros y tres porcentajes que suman cien, el ajuste es exacto por construcción. La validación está en los datos que el ajuste no usa: los salarios.

![Figura 3. Prima salarial por tamaño y proporción de establecimientos frenados que el modelo deduce del reparto del empleo de cada censo. Línea llena: estratos con cortes en 50 y 500 personas (obreros hasta 1954). Línea de rayas: cortes en 50 y 100, los únicos que permite el censo de 1985. Rombos: elasticidad del salario al tamaño medida en los censos de 1974 y 1985, que el ajuste no usa. Fuente: elaboración propia (tablas A23 y A25).](figuras/figura3_modelo_prima_y_freno.png){width=80%}

La prima que el modelo predice para 1973 está entre 0,16 y 0,19, según los cortes, y la de 1984 es 0,23 (figura 3). La elasticidad del salario al tamaño medida en los censos, que no entra en el ajuste, es 0,16 y 0,23: el error de predicción no supera las cuatro centésimas. De la brecha de producto el modelo reproduce el signo y no la magnitud: en 1973 da 0,53 y 1,19 del promedio para los establecimientos de hasta cinco y de más de cien ocupados, contra 0,35 y 1,39. El tamaño medio lo reproduce para 1984 (12,2 ocupados por establecimiento contra 12,6) pero no para 1954 (14,0 contra 9,4; tabla A24).

El segundo resultado es de carácter temporal. Entre 1935 y 1973 la prima implícita casi no se mueve, y la proporción frenada sube de 0,46 en 1935 y 0,48 en 1946 a 0,54 en 1954 y 0,58 en 1963, y vuelve a 0,45 en 1973. Entre 1973 y 1984, con cortes comparables, la prima sube de 0,19 a 0,23, menos que la medida, y la proporción frenada baja de 0,27 a 0,21. En el modelo, entonces, lo que cambia entre 1946 y 1963 es el freno, y lo que cambia entre 1973 y 1984 es la prima. Respecto de la misma economía con la prima de Estados Unidos y sin freno, el producto de 1973 es entre 8 % y 9 % menor, y entre 5 % y 7 % con la prima sola (tabla A25).

El modelo tiene cuatro límites. El freno no se mide: es lo que el modelo requiere para reducir el estrato medio, y cualquier otra causa que lo reduzca recibiría el mismo nombre. Su nivel depende de los cortes y ya es 0,46 en 1935; lo que tiene contenido es su variación entre censos, y en las escalas finas de 1973 no hay una concentración de establecimientos cerca de los 50 ocupados. La prima de 1935 y 1946 no está validada: el modelo requiere 0,18 y los salarios entre ramas de esos censos sugieren menos (tabla A17). La cercanía con los salarios depende de $\gamma$: con 0,80, el valor de Garicano, Lelarge y Van Reenen (2016), la prima implícita queda por debajo de la medida, y con 2/3, por encima (tabla A26); la proporción frenada casi no cambia. Y el modelo es estático y genera pocos talleres: de 11 % a 14 % del empleo en establecimientos de hasta diez personas, contra 18 % a 30 % en los censos.

# 7. Discusión

El costo de eficiencia de la sustitución de importaciones no aparece en un agro gravado ni en ramas protegidas de más, sino en una industria con una base amplia de talleres cuyo producto por ocupado es muy inferior al de las plantas grandes de su rama. Los datos y el modelo son compatibles con dos distorsiones: un costo laboral que sube con el tamaño y un freno al crecimiento de los establecimientos medianos.

Las reglas que encarecen el trabajo asalariado datan de 1943-1955: los convenios colectivos y el aguinaldo, que los pequeños industriales resistieron (Brennan y Rougier, 2009), y una legislación que volvió difícil despedir o reubicar personal (Díaz Alejandro, 1970), con comisiones internas que limitaban la reorganización del trabajo (Rougier, 2012). Pero la brecha no nace ahí. En 1935 la mitad de la producción salía de 671 sociedades anónimas y el resto incluía una masa de unidades artesanales (Schvarzer, 1996), la producción por persona ya subía con el tamaño entre camadas de fundación (tabla A13) y las ramas de planta más grande ya pagaban más (tabla A17). La lectura compatible con estos datos es que esas reglas no crearon esa brecha, pero pudieron contribuir a impedir que se cerrara.

El aumento del freno desde 1946 coincide con la escasez de divisas. Los censos de 1946 a 1950 cuentan entre 82.000 y 86.000 establecimientos; el de 1954, 152.000, de los que unos 52.000 declaran haberse fundado entre 1951 y 1954, con dos obreros en promedio (figura A2). Las importaciones de bienes de consumo no duradero caen 74 % entre 1948 y 1952 (CEPAL, 1958), y Belini (2009) fecha en 1952 una protección indiscriminada. No fue un plan de protección por ramas: el arancel casi no se usó y lo que operó fue la administración de las divisas escasas (Belini, 2014). En los términos de Ferguson (1767), fue resultado de la acción humana y no de la ejecución de un designio humano. Por eso no deja un grupo de comparación: la entrada de talleres fue general y no guarda relación con la exposición de cada industria a las importaciones (tablas A9 y A10), y parte del salto es cobertura del censo de 1954 (tabla A29). Una administración de divisas que raciona insumos y equipos importados limita el tamaño sin encarecerlo, que es lo que hace el freno del modelo. Pero no se encontró evidencia de que los permisos se repartieran según el tamaño, y los establecimientos que sobreviven de un censo a otro crecen casi al mismo ritmo antes y después de 1946 (tabla A14).

La protección general es el complemento que estos datos no permiten contrastar. En un mercado cerrado el precio lo fija el productor local de mayor costo, y eso deja lugar tanto para el taller como para la prima salarial de la planta grande: Díaz Alejandro (1970) lo describe como una fragmentación ineficiente al abrigo de una protección total. La rebaja de aranceles de 1976-1977 (Nogués, 1986) no se asocia con cambios en el tamaño medio de las ramas hasta 1984 (tabla A12). En 1993, tras la apertura de 1989-1991, la brecha por tamaño es menor que en 1984; parte de la baja es de medición, y la prima salarial no baja (tabla A18). Ninguno de los dos episodios separa la protección de los demás cambios del período.

El contraste entre explicaciones usa un solo censo, con 64 % del personal y sin las plantas más grandes. Las medidas mueven trabajo con el capital dado; el reparto del capital entre ramas solo se aproxima en el apéndice (tabla A21). Una participación del salario constante es compatible con un costo laboral mayor en las plantas grandes y también con trabajo más calificado: ni los datos ni el modelo, que llama prima a las dos cosas, las separan.

# 8. Conclusión

La mala asignación del trabajo durante la sustitución de importaciones no estuvo entre sectores, y fue chica entre ramas y entre regiones. Estuvo entre establecimientos chicos y grandes de una misma rama: una brecha de entre 6 % y 16 % del producto industrial, que en Estados Unidos casi no existe y que en 1973 queda entre 3 % y 8 % al considerar los salarios. Esa brecha acompaña al salario, y no a la protección de cada rama, al capital por ocupado ni a la dependencia de crédito. Un modelo con una prima salarial por tamaño y un freno al crecimiento, calibrado con Estados Unidos, predice a partir del reparto del empleo la prima que miden los salarios de 1973 y 1984, e interpreta los años de 1946 a 1963 como un aumento del freno. Lo primero es una validación fuera de muestra; lo segundo, una interpretación que requiere una medida independiente.

Los resultados son preliminares: identificar el origen de las distorsiones requiere dos elementos. El primero, una variación del costo laboral que las firmas no elijan: una norma con umbral de tamaño o una apertura duradera, como la de 1989-1991; exige el cruce de rama por tamaño, inédito. El segundo, una medida del freno ajena al modelo, como registros de permisos de cambio.

La ganancia medida es un efecto de nivel: aun la cifra mayor, extendida a toda la economía, equivale a unos cuatro años de la diferencia de crecimiento con España e Italia, y no explica el rezago. Los datos son compatibles con un costo sobre todo dinámico: talleres que, a diferencia de Japón, no acompañaron a la planta grande, y establecimientos que en su mayoría no perduraron. Falta un modelo con entrada y crecimiento.

\newpage

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Referencias

Becker, R., Gray, W. y Marvakov, J. (2021). *NBER-CES Manufacturing Industry Database*. National Bureau of Economic Research. https://www.nber.org/research/data/nber-ces-manufacturing-industry-database

Belini, C. (2009). *La industria peronista. 1946-1955: políticas públicas y cambio estructural*. Edhasa.

Belini, C. (2014). *Convenciendo al capital. Peronismo, burocracia, empresarios y política industrial, 1943-1955*. Imago Mundi.

Belini, C. (2017). *Historia de la industria en la Argentina. De la Independencia a la crisis de 2001*. Sudamericana.

Berlinski, J. y Schydlowsky, D. M. (1982). Argentina. En B. Balassa (Ed.), *Development strategies in semi-industrial economies* (pp. 83-122). Johns Hopkins University Press.

Bolt, J. y van Zanden, J. L. (2025). Maddison-style estimates of the evolution of the world economy: A new 2023 update. *Journal of Economic Surveys*, 39(2), 631-671.

Brennan, J. P. y Rougier, M. (2009). *The politics of national capitalism: Peronism and the Argentine bourgeoisie, 1946-1976*. Pennsylvania State University Press.

CEPAL (1958). *El desarrollo económico de la Argentina. Anexo: algunos estudios especiales y estadísticas macroeconómicas preparados para el informe*. E/CN.12/429/Add.4. Naciones Unidas, Comisión Económica para América Latina.

CEPAL (1959). *El desarrollo económico de la Argentina. I. Los problemas y perspectivas del crecimiento económico argentino*. E/CN.12/429/Rev.1. Naciones Unidas, Departamento de Asuntos Económicos y Sociales.

Díaz Alejandro, C. F. (1970). *Essays on the economic history of the Argentine Republic*. Yale University Press.

Easterly, W. y Fischer, S. (1995). The Soviet economic decline. *The World Bank Economic Review*, 9(3), 341-371.

Feenstra, R. C., Inklaar, R. y Timmer, M. P. (2015). The next generation of the Penn World Table. *American Economic Review*, 105(10), 3150-3182.

Ferguson, A. (1767). *An essay on the history of civil society*. Edimburgo.

Galiani, S. y Porto, G. G. (2010). Trends in tariff reforms and in the structure of wages. *Review of Economics and Statistics*, 92(3), 482-494.

Garicano, L., Lelarge, C. y Van Reenen, J. (2016). Firm size distortions and the productivity distribution: Evidence from France. *American Economic Review*, 106(11), 3439-3479.

Gatto, F., Gutman, G. y Yoguel, G. (1988). *Reestructuración industrial en la Argentina y sus efectos regionales, 1973-1984*. Documento de trabajo n.º 14, Programa CFI-CEPAL. CEPAL, LC/BUE/R.112.

Guner, N., Ventura, G. y Xu, Y. (2008). Macroeconomic implications of size-dependent policies. *Review of Economic Dynamics*, 11(4), 721-744.

Hsieh, C.-T. y Klenow, P. J. (2009). Misallocation and manufacturing TFP in China and India. *Quarterly Journal of Economics*, 124(4), 1403-1448.

Hsieh, C.-T. y Klenow, P. J. (2014). The life cycle of plants in India and Mexico. *Quarterly Journal of Economics*, 129(3), 1035-1084.

INDEC (varios años). Censo Industrial de 1935; IV Censo General de la Nación, tomo III: Censo Industrial de 1946; Censo Industrial 1950; Censo Industrial 1954; Censo Nacional Económico 1963; Censo Nacional Económico 1974; Censo Nacional Económico 1985; Censo Nacional Económico 1994. Biblioteca del Instituto Nacional de Estadística y Censos. https://biblioteca.indec.gob.ar

Kaneda, H. (1980). *Development of small and medium enterprises and policy response in Japan: An analytical survey* (Studies in Employment and Rural Development 52). Banco Mundial.

Katz, J. y Kosacoff, B. (1989). *El proceso de industrialización en la Argentina: evolución, retroceso y prospectiva*. Centro Editor de América Latina y CEPAL.

Kulfas, M. y Salles, A. (2018). *Base de Información Industrial Censal de la Argentina (BIICA)*. Escuela de Economía y Negocios, Universidad Nacional de San Martín. https://www.unsam.edu.ar/escuelas/eeyn/centros/palp/base.php

Lucas, R. E., Jr. (1978). On the size distribution of business firms. *Bell Journal of Economics*, 9(2), 508-523.

McMillan, M. y Rodrik, D. (2011). *Globalization, structural change and productivity growth* (NBER Working Paper 17143). National Bureau of Economic Research.

Midrigan, V. y Xu, D. Y. (2014). Finance and misallocation: Evidence from plant-level data. *American Economic Review*, 104(2), 422-458.

Neumeyer, P. A. y Sandleris, G. (2010). *Understanding productivity during the Argentine crisis*. Universidad Torcuato Di Tella.

Nogués, J. J. (1986). *The nature of Argentina's policy reforms during 1976-81* (World Bank Staff Working Paper 765). Banco Mundial.

Our World in Data (2025). *Life expectancy; Child mortality rate; Average years of schooling; Literacy rate* [series compiladas]. https://ourworldindata.org

Rajan, R. G. y Zingales, L. (1998). Financial dependence and growth. *American Economic Review*, 88(3), 559-586.

Restuccia, D. y Rogerson, R. (2017). The causes and costs of misallocation. *Journal of Economic Perspectives*, 31(3), 151-174.

Rougier, M. (2012). *La economía del peronismo. Una perspectiva histórica*. Sudamericana.

Schvarzer, J. (1996). *La industria que supimos conseguir. Una historia político-social de la industria argentina*. Planeta.

Timmer, M. P., de Vries, G. J. y de Vries, K. (2015). Patterns of structural change in developing countries. En J. Weiss y M. Tribe (Eds.), *Routledge handbook of industry and development* (pp. 65-83). Routledge.

Tybout, J. R. (2000). Manufacturing firms in developing countries: How well do they do, and why? *Journal of Economic Literature*, 38(1), 11-44.

U.S. Bureau of the Census (s. f.). *Census establishment size distribution data, 1963, 1967, 1972*. Harvard Dataverse. https://doi.org/10.7910/DVN/QAWUV5

\newpage

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Apéndice

| Indicador | Argentina, 1950 | Argentina, 1975 | España, 1950 | España, 1975 | Italia, 1950 | Italia, 1975 |
|:----------------------------------------|--------:|--------:|--------:|--------:|--------:|--------:|
| Producto por habitante (dólares de 2011) | 7.949 | 13.284 | 3.459 | 12.380 | 5.582 | 17.607 |
| Esperanza de vida al nacer (años) | 61,3 | 67,0 | 61,8 | 73,5 | 65,7 | 72,7 |
| Mortalidad antes de los 5 años (por mil) | 94 | 63 | 103 | 22 | 89 | 23 |
| Años de escolaridad, 15 a 64 años | 4,9 | 7,0 | 3,8 | 6,2 | 4,4 | 6,5 |
| Alfabetización (%) | 87,5 | 93,9 | 82,5 | 92,8 | 87,5 | 96,5 |

: Tabla A1. Indicadores de nivel de vida, alrededor de 1950 y de 1975. El producto por habitante de la segunda columna de cada país es de 1974; la alfabetización, de 1980 (Argentina) y 1981 (España e Italia). Fuentes: Bolt y van Zanden (2025) y Our World in Data (2025), que compila datos de Naciones Unidas, Gapminder, Barro y Lee, y UNESCO.

| | Argentina | España | Italia |
|:------------------------------------------------------|----------:|----------:|----------:|
| **Productividad laboral, 1950-1974 (GGDC)** | 1,56 | 5,43 | 5,26 |
| Dentro de los sectores | 1,51 | 3,48 | 3,01 |
| Cambio estructural | 0,05 | 1,96 | 2,25 |
| **Producto por ocupado, 1954-1974 (Penn World Table)** | 2,44 | 5,60 | 5,62 |
| Aporte del capital | 2,02 | 2,14 | 2,43 |
| Aporte del capital humano | 0,31 | 0,38 | 0,46 |
| Productividad total de los factores | 0,10 | 3,08 | 2,73 |

: Tabla A2. Crecimiento anual y sus componentes, en puntos porcentuales. Italia: 1951-1974 en la primera parte. Las dos fuentes miden producto y empleo de manera distinta y no coinciden en el crecimiento total. Fuente: elaboración propia con datos de Timmer, de Vries y de Vries (2015) y de Feenstra, Inklaar y Timmer (2015).

| Nivel | Fuente | Período |
|:----------------------|:--------------------------------------------------------|:------------------|
| Entre sectores | GGDC 10-Sector Database: Argentina, España e Italia | 1950-2011 |
| Entre ramas de la industria | BIICA, 79 ramas en 22 divisiones; NBER-CES para la participación del salario | 1935-1993 |
| Entre regiones | Censos industriales de 1946 y 1954 y Censo Nacional Económico de 1963; jurisdicción por grupo de industria | 1946-1963 |
| Entre tamaños de establecimiento | Censos nacionales económicos de 1963, 1974, 1985 y 1994 | 1963-1993 |
| Tamaño y fundación | Censos industriales de 1935, 1946, 1950 y 1954 | 1935-1954 |
| Importaciones | CEPAL (1958), anexo IV: importaciones por tipo de bien, a precios de 1950 | 1946-1955 |
| Insumos importados | CEPAL (1959), anexo I: matriz de insumo-producto, 15 sectores industriales | 1950 |
| Ramas por escala de ocupación | Censo Nacional Económico 1974, cuadro por rama a cinco dígitos y dieciséis escalas | 1973 |
| Explicaciones | Rajan y Zingales (1998), dependencia de financiamiento; Nogués (1986), aranceles; Belini (2014), crédito del Banco Industrial | 1944-1977 |
| Obreros por tamaño de establecimiento | Díaz Alejandro (1970), tablas 90 y 135 del apéndice estadístico, a partir de los censos industriales | 1935-1954 |
| Sueldos y salarios por rama y por grupo de industria | Censos industriales de 1935 (cuadro 3), 1946 (cuadros 2 y 3), 1950 (cuadro 2) y 1954 (cuadro 1) | 1935-1954 |
| Referencia | Census of Manufactures de Estados Unidos, por tamaño de establecimiento | 1963, 1967 y 1972 |

: Tabla A3. Fuentes por nivel de análisis.

| Nivel | Ganancia de igualar (% del producto industrial) | Años |
|:------------------------------------|:----------------------------|:--------------------------------|
| Entre divisiones industriales | 1,6 a 4,7 | 1935 a 1993; mínimo en 1953, máximo en 1984 |
| Entre regiones, dentro del grupo de industria | 2,0 a 2,4 | 1946, 1953 y 1963 |
| Entre tamaños de establecimiento | 5,9; 8,6; 15,6; 4,0 | 1963, 1973, 1984 y 1993 |
| Entre tamaños, dentro de cada división | 5,7; 10,7; 3,5 | 1973, 1984 y 1993 |
| Entre tamaños, Estados Unidos | 0,6; 0,3; 0,4 | 1963, 1967 y 1972 |
| Entre tamaños, descontando calificación | 2,9 a 7,8 | 1973 |

: Tabla A4. Ganancia de igualar el producto marginal del trabajo, por nivel. Capital fijo, elasticidad de sustitución 3 y participaciones del salario de Estados Unidos. Entre divisiones: 20 divisiones, sin tabaco ni refinación de petróleo. Entre regiones: sin tabaco, petróleo ni varios. El dato de 1993 es aproximado. Fuente: elaboración propia.

| | Hasta 5 | 6 a 10 | 11 a 50 | 51 a 100 | Más de 100 |
|:--------------------------------------------|--------:|--------:|--------:|--------:|----------:|
| **Valor agregado por ocupado (promedio = 1)** | | | | | |
| Argentina, 1963 | 0,48 | 0,61 | 0,88 | 1,12 | 1,34 |
| Argentina, 1973 | 0,35 | 0,51 | 0,70 | 0,99 | 1,39 |
| Argentina, 1984 | 0,26 | 0,34 | 0,58 | 0,90 | 1,61 |
| Argentina, 1993 (aproximado) | 0,47 | 0,68 | 0,95 | 1,17 | 1,26 |
| Estados Unidos, 1963 | 0,88 | 0,79 | 0,81 | 0,84 | 1,06 |
| Estados Unidos, 1972 | 0,97 | 0,86 | 0,84 | 0,83 | 1,05 |
| **Empleo (%)** | | | | | |
| Argentina, 1973 | 14,9 | 6,9 | 19,5 | 9,4 | 49,4 |
| Estados Unidos, 1972 | 1,1 | 1,7 | 12,1 | 9,9 | 75,2 |
| **Establecimientos (%)** | | | | | |
| Argentina, 1973 | 74,6 | 11,0 | 11,0 | 1,6 | 1,7 |
| Estados Unidos, 1972 | 35,9 | 14,9 | 29,9 | 8,2 | 11,0 |

: Tabla A5. Productividad, empleo y establecimientos según el tamaño del establecimiento. Las clases de Estados Unidos son de 1 a 4, 5 a 9, 10 a 49, 50 a 99 y 100 y más empleados. En la Argentina el personal es el ocupado a la fecha de cada relevamiento (setiembre de 1974 para el censo de 1974), no el promedio del año al que se refiere el valor agregado: para 1973 el censo da 1.525.221 ocupados, y Gatto, Gutman y Yoguel (1988), con el promedio anual de asalariados más el personal no remunerado, 1.364.300. Fuente: elaboración propia con datos de los censos económicos (INDEC) y del Census of Manufactures.

\newpage

| Censo | Ramas | Protección, sola | Protección, con el tamaño | Tamaño medio | R² |
|:------|------:|-----------------:|-----------------:|-----------------:|-----:|
| 1953 | 68 | −0,20 (0,10) | −0,22 (0,09) | 0,09 (0,05) | 0,12 |
| 1963 | 77 | 0,04 (0,16) | 0,06 (0,14) | 0,23 (0,05) | 0,26 |
| 1973 | 74 | 0,10 (0,14) | 0,02 (0,12) | 0,19 (0,05) | 0,23 |
| 1984 | 74 | 0,25 (0,20) | 0,20 (0,16) | 0,30 (0,05) | 0,37 |
| 1993 | 75 | −0,06 (0,15) | −0,01 (0,13) | 0,23 (0,06) | 0,24 |
| 2003 | 75 | 0,01 (0,18) | 0,06 (0,15) | 0,36 (0,08) | 0,34 |

: Tabla A6. Regresiones del logaritmo del valor agregado por ocupado relativo de cada rama. Errores estándar robustos entre paréntesis. La tercera columna es la regresión con la protección nominal de 1969 como única variable; las tres siguientes, la regresión con la protección y el tamaño medio (logaritmo de los ocupados por establecimiento), con su R². Ramas de la BIICA sin petróleo ni tabaco. El coeficiente del tamaño es significativo al 5 % en todos los censos, en 1953 en el límite. El de la protección no se distingue de cero desde 1963; en 1953 es negativo y significativo cuando se controla por el tamaño. El censo de 2003 queda fuera del período del trabajo y se comenta al final del apéndice. Fuente: elaboración propia con datos de la BIICA y de Berlinski y Schydlowsky (1982).

![Figura A1. Distribución y dispersión del tamaño de los establecimientos industriales, Argentina y Estados Unidos.](figuras/figuraA1_distribucion_del_tamanio.png){width=100%}

![Figura A2. Establecimientos industriales según año de fundación y recuento de cada censo, 1935-1954.](figuras/figuraA2_anio_de_fundacion.png){width=100%}

\newpage

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Las brechas después de la apertura: extensión a 2003

El período del trabajo termina en el censo de 1994. La BIICA incluye además el Censo Nacional Económico 2004/2005, con datos de 2003, y permite extender diez años las medidas entre ramas (tabla A7). La medida por tamaño no se puede extender: no se dispone de un cuadro de valor agregado por tamaño de local para 2003.

| | 1973 | 1984 | 1993 | 2003 |
|:--------------------------------------------------|-----------:|-----------:|-----------:|-----------:|
| Dispersión del valor agregado por ocupado entre ramas (desvío del logaritmo) | 0,44 | 0,58 | 0,45 | 0,53 |
| Ganancia de igualar el producto marginal entre divisiones (% del producto industrial) | 3,1 | 4,7 | 2,0 | 4,1 |
| Coeficiente del tamaño medio de la rama (tabla A6) | 0,19 | 0,30 | 0,23 | 0,36 |
| Ganancia de igualar el producto marginal entre tamaños (% del producto industrial) | 8,6 | 15,6 | 4,0 | s. d. |
| Ocupados por establecimiento | 12,1 | 12,8 | 11,2 | 12,2 |

: Tabla A7. Brechas entre ramas y entre tamaños, 1973 a 2003. Dispersión entre las ramas de la BIICA, ponderada por empleo, sin petróleo ni tabaco. Ganancia entre 20 divisiones, con los supuestos de la tabla A4. El dato por tamaño de 1993 es aproximado. Fuente: elaboración propia con datos de la BIICA, la NBER-CES y los censos económicos.

La serie no muestra una caída sostenida de las brechas con la apertura. Suben entre 1973 y 1984, con la apertura de 1976-1981 en el medio. Bajan en 1993, después de la apertura de 1989-1991. Y en 2003 las brechas entre ramas vuelven cerca del nivel de 1984, con la asociación más alta de la serie entre el valor agregado por ocupado de una rama y el tamaño medio de sus establecimientos.

Esta evolución no permite atribuir los cambios a la política comercial. Cada censo es una sola observación, y cada apertura coincidió con otros cambios: inflación, tipo de cambio real y crisis financieras. Cada fecha tiene además un problema propio de medición. El dato de 1984 es de un año de inflación muy alta, el dato por tamaño de 1993 cubre 15 de las 22 divisiones y 2003 sigue a la devaluación de 2002, que modificó los precios relativos entre ramas. Con datos de firmas, Neumeyer y Sandleris (2010) encuentran que la ganancia potencial sube de 50-55 % en los años normales de 1997-2002 a 60-80 % en 2002.

Una comparación entre ramas dentro de un mismo período descuenta los cambios comunes a toda la industria. La tabla A8 relaciona el cambio de cada rama entre dos censos con su protección nominal de 1969. Las ramas más protegidas agrandaron más sus establecimientos entre 1963 y 1973. Entre 1973 y 1993 los redujeron más que el resto, sin perder más establecimientos. Entre 1993 y 2003 lo que cae más en esas ramas es la cantidad de establecimientos y de ocupados, sin cambio en el tamaño medio.

| Período | Ramas | Establecimientos | Ocupados | Ocupados por establecimiento |
|:----------|------:|-----------------:|-----------------:|-----------------:|
| 1963-1973 | 74 | −0,37 (0,26) | −0,03 (0,20) | 0,35 (0,15) |
| 1973-1984 | 74 | −0,12 (0,12) | −0,33 (0,11) | −0,21 (0,09) |
| 1984-1993 | 74 | 0,48 (0,27) | 0,18 (0,23) | −0,30 (0,18) |
| 1973-1993 | 74 | 0,36 (0,26) | −0,15 (0,23) | −0,51 (0,21) |
| 1993-2003 | 75 | −0,41 (0,12) | −0,36 (0,14) | 0,05 (0,11) |

: Tabla A8. Coeficiente de la protección nominal de 1969 en regresiones del cambio de cada rama entre dos censos (diferencia de logaritmos). Errores estándar robustos entre paréntesis. Ramas de la BIICA sin petróleo ni tabaco. Fuente: elaboración propia con datos de la BIICA y de Berlinski y Schydlowsky (1982).

Es un indicio y no una prueba. Hay una sola medida de protección, anterior a las dos aperturas, y algunas ramas cambian de clasificación entre censos. Una primera prueba con los aranceles de 1976 y 1977 no encuentra relación con el cambio del tamaño medio de las ramas (tabla A12). Por división, la brecha por tamaño baja en todas entre 1984 y 1993, sin relación clara con la protección previa (tabla A18). Medir por rama la apertura de 1989-1991, que no se revirtió, queda para un trabajo posterior.

\newpage

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## La entrada de talleres de 1946-1953 y la restricción de importaciones

Si la restricción de importaciones hizo surgir los talleres, la entrada debería haber sido mayor en las industrias más expuestas. Se usan dos medidas de exposición. La primera es la caída de las importaciones que compiten con cada grupo de industria entre 1946-1948 y 1951-1954, con las series de la CEPAL (1958) (tabla A9). La segunda es la dependencia de insumos importados de cada sector, tomada de la matriz de insumo-producto de 1950 (CEPAL, 1959): el racionamiento de divisas también limitaba los insumos. La matriz no publica las importaciones por industria de origen, de modo que no permite medir la competencia importada rama por rama.

| Grupo de industria | Importaciones (%) | Establecimientos, 1946-1953 (%) | Ocupados por establecimiento, 1946 y 1953 | Establecimientos, 1935-1946 (%) |
|:----------------------------|---------------:|------------------:|:------------------:|------------------:|
| Alimentos y bebidas | −23 | 25 | 13,0 y 10,2 | 60 |
| Textiles y confecciones | −51 | 75 | 15,5 y 10,6 | 174 |
| Madera y muebles | −10 | 99 | 10,9 y 5,4 | 109 |
| Papel e imprenta | −33 | 30 | 17,7 y 12,3 | 49 |
| Químicos | −10 | 39 | 25,0 y 22,2 | 97 |
| Piedras, vidrio y cerámica | −22 | 92 | 10,1 y 5,8 | 182 |
| Metales | −13 | 94 | 13,3 y 8,8 | 113 |
| Vehículos y maquinaria | −53 | 78 | 14,1 y 13,2 | 2 |
| Maquinaria eléctrica | −61 | 154 | 11,1 y 9,5 | 357 |
| Varios | −81 | 96 | 10,5 y 5,5 | 271 |

: Tabla A9. Importaciones competidoras y establecimientos por grupo de industria. Importaciones a precios de 1950: variación entre el promedio de 1946-1948 y el de 1951-1954, sumando los bienes finales y los intermedios de cada industria. Quedan fuera tabaco, cuero, caucho y derivados del petróleo, que no tienen una serie de importaciones competidoras. Fuente: elaboración propia con datos de la CEPAL (1958) y de la BIICA.

| Medida de exposición | Unidades | Establecimientos, 1946-1953 | Ocupados por establecimiento, 1946-1953 | Establecimientos, 1935-1946 |
|:--------------------------|:-------------|------------------:|------------------:|------------------:|
| Caída de las importaciones competidoras | 10 grupos | 0,18 (0,11) | −0,04 (0,17) | 0,41 (0,17) |
| Insumos importados por peso de producción, 1950 | 69 ramas en 15 sectores | 2,95 (1,31) [0,14] | 0,23 (1,64) [0,90] | 0,87 (1,79) [0,64] |

: Tabla A10. Coeficiente de cada medida de exposición en regresiones del cambio entre censos (diferencia de logaritmos). Errores estándar entre paréntesis. Primera fila: caída de las importaciones en logaritmos, errores robustos; las correlaciones de rangos son 0,15, 0,22 y 0,30. Segunda fila: ramas de la BIICA con datos en los dos censos (65 en 1935-1946), errores agrupados en los 15 sectores de la matriz y, entre corchetes, el valor p de una prueba de signos por sector para pocos grupos. La última columna es anterior a la restricción y sirve de control. Fuente: elaboración propia con datos de la CEPAL (1958, 1959) y de la BIICA.

Ninguna de las dos medidas se asocia con la entrada. La relación con la caída de las importaciones es débil y ya estaba presente entre 1935 y 1946, antes de la restricción. La relación con los insumos importados no se distingue de cero, y es más fuerte entre 1953 y 1963 (6,30, con un error estándar de 2,48) que durante la restricción, lo que sugiere una tendencia de las industrias metalmecánicas y eléctricas más que un efecto de la escasez de divisas. El tamaño medio baja en los diez grupos. Un movimiento tan parejo es compatible con una causa común a toda la industria, incluido el cambio de cobertura del censo de 1954. Con diez grupos y quince sectores estas pruebas no detectarían un efecto chico.

\newpage

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Las explicaciones de la brecha por tamaño frente a los datos

El censo de 1974 publica, para cada rama a cinco dígitos, los datos de dieciséis escalas de ocupación. Con ese cuadro se compara, dentro de cada rama, cómo cambian con el tamaño el valor agregado por ocupado, el salario, la fuerza motriz y la participación del salario (tabla A11). La tabla A12 reúne las pruebas de las explicaciones que predicen diferencias entre ramas o entre grupos de industria.

| Variable | Todas las escalas | Once ocupados y más |
|:----------------------------------------------|------------------:|------------------:|
| Valor agregado por ocupado | 0,183 (0,019) | 0,160 (0,037) |
| Salario por remunerado | 0,051 (0,027) | 0,162 (0,032) |
| Remunerados sobre ocupados | 0,256 (0,052) | 0,031 (0,004) |
| Participación del salario en el valor agregado | 0,111 (0,037) | 0,006 (0,044) |
| Ídem, imputando salario a dueños y familiares | −0,145 (0,029) | −0,025 (0,041) |
| Excedente por ocupado | 0,132 (0,034) | 0,144 (0,061) |
| Fuerza motriz por ocupado | −0,059 (0,023) | −0,028 (0,038) |
| Valor agregado por ocupado, con la fuerza motriz como control | 0,184 (0,021) | 0,153 (0,041) |

: Tabla A11. Elasticidad al tamaño dentro de la rama, 1973. Coeficiente del logaritmo del tamaño medio de la escala en regresiones con efectos fijos de rama a cinco dígitos, ponderadas por personal; errores estándar agrupados por rama entre paréntesis. Filas controladas del cuadro por rama y escala, sin tabaco ni refinación de petróleo: 952 escalas de 146 ramas y 642 de 128; en las dos últimas filas, 1.001 de 147 y 643 de 128. La participación del salario es 0,24 en los establecimientos de hasta diez ocupados (0,57 si a dueños y familiares se les imputa el salario de los remunerados de su escala), 0,35 de 11 a 50, 0,33 de 51 a 100, 0,34 de 101 a 300 y 0,35 en los de más de 300. Fuente: elaboración propia con datos del Censo Nacional Económico 1974 (INDEC).

| Explicación | Prueba | Unidades | Coeficiente | p |
|:----------------------|:--------------------------------|:----------------|---------------:|-----:|
| Protección de la rama | Elasticidad de la rama (1973) sobre la protección nominal de 1969 | 126 ramas | −0,005 (0,041) | |
| Falta de crédito | Elasticidad de la rama (1973) sobre la dependencia de financiamiento externo | 126 ramas, 32 sectores | 0,018 (0,056) | 0,78 |
| Acceso al capital | Fuerza motriz por ocupado sobre tamaño, dentro de la rama (1973) | 1.001 escalas, 147 ramas | −0,059 (0,023) | |
| Rebaja de aranceles de 1976-1977 | Cambio del tamaño medio de la rama, 1973-1984 | 46 ramas, 14 industrias | −0,38 (0,53) | 0,72 |
| Rebaja de aranceles de 1976-1977 | Cambio de los establecimientos de la rama, 1973-1984 | 46 ramas, 14 industrias | 0,51 (0,21) | 0,12 |
| Caída de importaciones de la guerra | Cambio de los establecimientos de la rama, 1935-1946 | 59 ramas, 10 grupos | 0,04 (0,28) | 0,89 |
| Crédito del Banco Industrial, 1946-1953 | Cambio de los establecimientos de la rama, 1946-1953 | 69 ramas, 12 grupos | 0,19 (0,10) | 0,11 |

: Tabla A12. Pruebas de las explicaciones que predicen diferencias entre ramas. Errores estándar entre paréntesis, agrupados por sector o por grupo de industria; p de un bootstrap por grupos con la hipótesis nula impuesta, para pocos grupos. La elasticidad de la rama es la del valor agregado por ocupado al tamaño. Protección: Berlinski y Schydlowsky (1982). Dependencia de financiamiento externo: Rajan y Zingales (1998). Aranceles: caída del logaritmo de uno más el arancel legal entre octubre de 1976 y diciembre de 1977 (Nogués, 1986). Guerra: caída de las importaciones competidoras de cada grupo entre 1937-1939 y 1943-1945 (CEPAL, 1958). Crédito: préstamos de 1946 a 1953 sobre la producción de 1946, con los cuadros de Belini (2014); entre los doce grupos la correlación de rangos es 0,59 (p = 0,05), pero el banco prestaba según la demanda de cada industria y el monto fue sobre todo a las empresas grandes (Rougier, 2012). Con tantas pruebas, un valor p cercano a 0,05 es esperable por azar. Fuente: elaboración propia.

Los cuadros de antigüedad de los censos de 1935, 1946 y 1954 clasifican los establecimientos por año de fundación. Las camadas viejas son establecimientos grandes y las nuevas, chicos. Eso permite dos comparaciones anteriores a 1963, el primer censo con valor agregado por tamaño: si la producción por persona ya subía con el tamaño (tabla A13) y si los establecimientos que ya existían crecieron menos después de 1946 (tabla A14).

| Censo | Camadas | Elasticidad al tamaño | Camadas de menos de 10 personas por establecimiento | Camadas de 20 y más |
|:--------|---------:|------------------:|----------------------:|------------------:|
| 1935 | 9 | 0,25 (0,10) | 0,74 | 1,10 |
| 1946 | 11 | 0,13 (0,07) | 0,84 | 1,05 |
| 1954 | 13 | 0,05 (0,05) | 0,92 | 0,97 |

: Tabla A13. Producción por persona y tamaño entre camadas de fundación. La tercera columna es la elasticidad de la producción por persona al tamaño medio de la camada (empleados y obreros por establecimiento), ponderada por personal, con error robusto; las dos últimas, la producción por persona relativa al promedio del censo. Es valor de producción y no valor agregado, y no cuenta dueños ni familiares, lo que eleva la producción por persona de los talleres familiares: la medida muestra que el gradiente existía en 1935 y no sirve para afirmar que se redujo. Fuente: elaboración propia con datos de los censos industriales de 1935, 1946 y 1954 (INDEC).

| Crecimiento anual (%) | 1935-1946 | 1946-1954 |
|:------------------------------------------------------|----------:|----------:|
| Obreros por establecimiento, siete camadas fundadas entre 1871 y 1935 | 2,7 | 2,4 |
| Obreros por establecimiento, camada de dos años al inicio del período | 4,3 | 2,3 |
| Obreros por establecimiento, camada de siete años al inicio del período | 2,2 | −0,3 |
| Obreros de las siete camadas | 4,0 | −2,6 |
| Establecimientos de las siete camadas | 1,3 | −5,1 |

: Tabla A14. Crecimiento de las camadas de fundación entre censos. Promedio de las siete camadas, en logaritmos; se toman 11 años para el primer período y 7,5 para el segundo. En 1954 los establecimientos fundados desde 1946 son 91.113 y ocupan 295.138 obreros; el total de obreros de la industria pasa de 938.387 en 1946 a 1.055.496 en 1954. Entre 1935 y 1946 la cantidad de establecimientos de cada camada aumenta, lo que es imposible para un grupo cerrado: el censo de 1946 tuvo más cobertura que el de 1935, y el de 1954 más que el de 1946. Por eso el crecimiento de los obreros de cada camada antes de 1946 está exagerado, y el freno de las camadas jóvenes después de 1946 puede deberse a los talleres que el censo de 1954 sumó. Fuente: elaboración propia con datos de los censos industriales de 1935, 1946 y 1954 (INDEC).

| Obreros por establecimiento | 1935 | 1939 | 1946 | 1954 | Aumento 1935-1946 | Aumento 1946-1954 |
|:--------------------|------:|------:|------:|------:|----------------:|----------------:|
| Hasta 10 | 19,5 | 18,2 | 17,9 | 19,6 | 76 (16 %) | 39 (33 %) |
| 11 a 50 | 21,5 | 21,9 | 23,2 | 22,4 | 115 (25 %) | 20 (17 %) |
| 51 a 500 | 37,7 | 37,9 | 36,2 | 32,6 | 162 (35 %) | 4 (3 %) |
| Más de 500 | 21,3 | 22,0 | 22,7 | 25,4 | 112 (24 %) | 55 (46 %) |

: Tabla A15. Obreros según el tamaño del establecimiento, 1935-1954. Las cuatro primeras columnas son porcentajes del total de obreros de cada censo (Díaz Alejandro, 1970, tabla 90). Las dos últimas son el aumento en miles de obreros y, entre paréntesis, su parte en el aumento total; se obtienen aplicando los porcentajes al total de obreros de los censos de 1935, 1946 y 1954 (472.152, 938.387 y 1.055.496), y por el redondeo de los porcentajes pueden diferir en una o dos unidades. El censo de 1954 cubrió más talleres que el de 1946, lo que exagera el aumento del primer estrato; el estancamiento del estrato de 51 a 500 no depende de eso. Obreros por establecimiento fundado en los años previos a cada censo: 5,9 (1931-1935, censo de 1935), 6,3 (1936-1939, censo de 1939), 6,0 (1942-1946, censo de 1946), 4,8 (1946-1950) y 2,3 (1951-1953, censo de 1954); los de 1935, 1946 y 1954 coinciden con la transcripción propia de los cuadros de antigüedad y el de 1939 es de Díaz Alejandro (1970, tabla 135). Fuente: elaboración propia con datos de Díaz Alejandro (1970) y de los censos industriales (INDEC).

| | Estados Unidos, 1972 | Argentina, 1973 |
|:------------------------------------------------|------------------:|------------------:|
| *Elasticidad al tamaño dentro de la industria* | | |
| Valor agregado por ocupado | 0,046 (0,006) | 0,160 (0,037) |
| Salario por remunerado | 0,058 (0,006) | 0,162 (0,032) |
| Participación del salario en el valor agregado | 0,012 (0,004) | 0,006 (0,044) |
| Industrias o ramas | 449 | 128 |
| *Ganancia de igualar el producto marginal entre tamaños, Argentina, 1973 (%)* | | |
| Trabajo medido por ocupados | | 8,6 |
| Ídem, ajustado por la composición observable del personal | | 7,8 |
| Ídem, descontando la prima salarial por tamaño de Estados Unidos | | 5,0 |
| Ídem, si toda la prima salarial argentina fuera calificación | | 2,9 |

: Tabla A16. La brecha por tamaño frente a Estados Unidos dentro de la industria. Elasticidades: coeficiente del logaritmo del tamaño medio de la clase en regresiones con efectos fijos de industria (449 industrias a cuatro dígitos, establecimientos de 10 empleados y más) o de rama (128 ramas a cinco dígitos, 11 ocupados y más), ponderadas por personal, con errores agrupados entre paréntesis. Con todas las clases de tamaño, las elasticidades de Estados Unidos son 0,037 y 0,053; con 50 empleados y más, 0,054 y 0,071. De los 42 puntos de prima salarial de los establecimientos argentinos de más de 100 ocupados sobre los de 11 a 50 (setiembre de 1974), 4 se deben a la composición entre obreros calificados, no calificados y personal fuera de producción. En la tercera ganancia el trabajo de cada clase se mide como ocupados por el tamaño medio elevado a 0,058, la elasticidad salarial de Estados Unidos: supone que es calificación la parte de la prima por tamaño que también existe allí; con las otras elasticidades de Estados Unidos va de 3,8 % a 5,3 %. Una selección de trabajadores calificados hacia las plantas grandes mayor que la de Estados Unidos daría el mismo resultado: la comparación acota la brecha, no separa el costo laboral de la calificación. Fuente: elaboración propia con datos del Census of Manufactures de 1972 (U.S. Bureau of the Census, s. f.) y del Censo Nacional Económico 1974 (INDEC).

| Censo | Ramas | Todas, ponderado | Todas, sin ponderar | Sin confección, ponderado | Sin confección, sin ponderar |
|:------|------:|------------------:|------------------:|------------------:|------------------:|
| 1935 | 186 | 0,043 (0,026) | 0,026 (0,027) | 0,073 (0,017) | 0,039 (0,022) |
| 1946 | 200 | 0,057 (0,016) | 0,080 (0,019) | 0,061 (0,017) | 0,086 (0,018) |
| 1973 | 156 | 0,079 (0,012) | 0,086 (0,014) | 0,075 (0,012) | 0,085 (0,014) |

: Tabla A17. Salario y tamaño medio de planta entre ramas, 1935, 1946 y 1973. Coeficiente del logaritmo del tamaño medio de la rama (personal remunerado por establecimiento) en regresiones del logaritmo del salario por remunerado de la rama, con efectos fijos de grupo de industria (13 grupos en 1935, 16 en 1946 y 9 divisiones en 1973) y errores robustos entre paréntesis; las columnas ponderadas usan el personal remunerado de la rama. Para 1973 se suman las filas controladas del cuadro por rama y escala; con las 85 ramas que tienen todas sus filas controladas el coeficiente ponderado es 0,076 (0,026). En los censos de 1935 y 1946 los sueldos incluyen lo pagado a trabajadores a domicilio, que no figuran en el personal, lo que eleva el salario medido de las ramas de confección: por eso se muestran los resultados con y sin ellas. Las diferencias entre censos están dentro de uno o dos errores estándar. La tabla compara ramas, no tamaños dentro de una rama: en 1973 la elasticidad dentro de la rama es 0,16 (tabla A16), y antes de 1973 los censos no permiten medirla. Entre los 16 grupos de industria, con datos de 1935 a 1954, el salario de los grupos de planta más grande sube en relación con el resto desde 1937, y sube lo mismo antes que después de 1943. Estos resultados no identifican un efecto de las reglas laborales de 1943-1955: muestran que la prima salarial de las actividades de planta grande es anterior. Fuente: elaboración propia con datos de los censos industriales de 1935, 1946, 1950 y 1954 y del Censo Nacional Económico 1974 (INDEC).

## La brecha por tamaño dentro de las divisiones, 1973-1993

La tabla A18 mide la brecha por tamaño dentro de cada división de la industria en los tres censos que publican ese cruce, y la compara con la protección previa a la apertura de 1989-1991, que no se había revertido cuando se levantó el censo de 1994. Entre 1973 y 1984 la elasticidad del valor agregado por ocupado al tamaño sube en siete de las ocho divisiones. Entre 1984 y 1993 baja en las ocho, y en toda la industria pasa de 0,39 a 0,16. La baja no guarda una relación clara con la protección previa: la correlación de rangos con la protección nominal de 1969 es 0,00, y pasa a −0,31 (p = 0,46) si se suman las divisiones del censo de 1994 que tienen clases de tamaño sin dato. Con ocho divisiones la comparación tiene poca potencia. La baja común tampoco puede atribuirse a la apertura: coincidió con la estabilización de 1991 y con otras reformas, y el dato de 1984 es de un año de inflación muy alta.

Hay dos salvedades sobre 1993. La primera es de definición. El censo de 1994 mide el valor agregado bruto, que descuenta todo el consumo intermedio, incluidos los servicios comprados; el valor agregado censal de 1974 y 1985 descuenta solo materias primas, combustibles, energía y trabajos de terceros. En 1993 el valor agregado es 35 % del valor de producción en los locales de hasta 5 ocupados y 27 % en los de más de 400; en 1984 era 50 % en los de hasta 5 y 58 % en los de más de 100. Parte de la baja de la tabla A18 viene de ahí. Con el valor de producción por ocupado, que no depende de esa definición, la elasticidad al tamaño entre los establecimientos de 11 ocupados y más, con efectos fijos de división, baja de 0,28 en 1984 a 0,13 en 1993: la brecha se reduce a la mitad, no desaparece. La segunda salvedad es que la prima salarial por tamaño no baja. Con los mismos establecimientos, la elasticidad de la remuneración por ocupado al tamaño es 0,16 en 1973, 0,23 en 1984 y 0,23 en 1993 (errores estándar de 0,03, 0,02 y 0,02), y en los tres censos la remuneración incluye los aportes patronales. Es un límite para la hipótesis del costo laboral según el tamaño: si la prima salarial bastara para generar la brecha de producto, la brecha no se habría reducido mientras la prima se mantenía. Los datos son compatibles con que la brecha de producto dependía, además, del mercado cerrado. Es un solo censo, levantado dos años después de la reforma, y entre 1984 y 1993 el empleo cae en proporciones parecidas en todos los tamaños (25 % en los establecimientos de hasta 50 ocupados y 29 % en los de más de 50, con los puestos por tamaño de todo el país del censo de 1994 y definiciones de empleo distintas en cada censo).

| División (CIIU Rev. 2) | 1973 | 1984 | 1993 | Cambio 1984-1993 | Protección de 1969 | Arancel de 1976 (%) |
|:------------------------------------|------:|------:|------:|---------:|---------:|---------:|
| 31 Alimentos, bebidas y tabaco | 0,23 | 0,34 | 0,18 | −0,16 | 0,17 | s. d. |
| 32 Textiles, confecciones y cuero | 0,19 | 0,29 | 0,04 | −0,25 | 0,58 | 140 |
| 33 Madera y muebles | 0,20 | 0,26 | 0,20 | −0,06 | 0,65 | s. d. |
| 34 Papel e imprenta | 0,27 | 0,33 | 0,17 | −0,16 | 0,43 | 29 |
| 35 Químicos, petróleo y caucho | 0,37 | 0,56 | 0,12 | −0,44 | 0,85 | 93 |
| 36 Minerales no metálicos | 0,35 | 0,39 | 0,24 | −0,15 | 0,40 | 70 |
| 37 Metálicas básicas | 0,28 | 0,23 | 0,02 | −0,21 | 0,57 | 79 |
| 38 Productos metálicos y maquinaria | 0,17 | 0,29 | 0,16 | −0,12 | 0,90 | 116 |
| Toda la industria | 0,27 | 0,39 | 0,16 | −0,23 | | |

: Tabla A18. Elasticidad del valor agregado por ocupado al tamaño dentro de cada división, 1973, 1984 y 1993, y protección previa a la apertura de 1989-1991. Pendiente del logaritmo del valor agregado por ocupado sobre el logaritmo del tamaño medio de la clase de tamaño, ponderada por personal: cinco clases en 1973 y 1984 y once en 1993. El cambio se calcula antes de redondear. Las divisiones del censo de 1994 (CIIU Rev. 3) se llevaron a la CIIU Rev. 2 y se usan las 15 que tienen dato en todas sus clases: 1993 no incluye tabaco, productos textiles, refinación de petróleo ni cuatro divisiones de maquinaria y equipo, con lo que quedan fuera 41 % del personal de la división 32 y 17 % del de la 38; la división 39 no puede armarse. Con todas las clases con dato las pendientes de 1993 son 0,28 en la división 31, 0,02 en la 32, 0,13 en la 35, 0,16 en la 38 y 0,19 en toda la industria. Protección nominal de 1969 de Berlinski y Schydlowsky (1982), llevada a divisiones con el empleo de 1973 de cada rama de la BIICA; arancel legal de octubre de 1976 de Nogués (1986), para las divisiones que cubre (s. d.: sin dato). Correlación de rangos entre el cambio de 1984-1993 y la protección de 1969: 0,00 (p = 1,00; con todas las clases con dato, −0,31, p = 0,46); con el arancel de 1976, en seis divisiones: −0,26 (p = 0,66). Con la diferencia entre el cambio de 1984-1993 y el de 1973-1984: −0,17 (p = 0,70; con todas las clases con dato, −0,40, p = 0,33) y −0,60 (p = 0,24). Valores p exactos, por permutación de las divisiones. Fuente: elaboración propia con datos de los censos económicos de 1974, 1985 y 1994 (INDEC), de Berlinski y Schydlowsky (1982), de Nogués (1986) y de la BIICA (Kulfas y Salles, 2018).

## Subcontratación y exportaciones de las ramas, 1973

Dos explicaciones más se pueden mirar con el censo de 1974, aunque no entran en el contraste del cuerpo. La primera es que el taller argentino trabaje poco para la planta grande y por eso no reciba de ella demanda ni técnica. El censo registra los pagos a terceros por trabajos industriales (contratistas, talleres que elaboran materiales del que encarga y trabajo a domicilio). Son 1,45 % del valor de producción de la industria, y pesan menos cuanto más grande es el establecimiento: 2,1 % en los de hasta 5 ocupados y 1,2 % en los de más de 100. Entre ramas, la brecha por tamaño no es menor donde la planta grande compra más trabajo a terceros (tabla A19). La medida es angosta: no cuenta las partes que un proveedor vende como producto propio.

| Cuartil de ramas | Ramas | Pagos a terceros de la planta grande (% de su producción) | Valor agregado por ocupado, chico sobre grande | Salario, chico sobre grande | Empleo en establecimientos de hasta 10 (%) |
|:---------|------:|-----------------:|-----------------:|--------------:|--------------:|
| 1 | 21 | 0,04 | 0,63 | 0,78 | 35 |
| 2 | 21 | 0,71 | 0,47 | 0,75 | 8 |
| 3 | 20 | 1,46 | 0,41 | 0,61 | 16 |
| 4 | 21 | 3,71 | 0,44 | 0,61 | 24 |

: Tabla A19. Subcontratación y brecha por tamaño entre ramas, 1973. Las 83 ramas a cinco dígitos que tienen a la vez establecimientos de hasta 10 y de más de 100 ocupados, ordenadas en cuartiles según los pagos a terceros por trabajos industriales de los establecimientos de más de 100 ocupados; promedios ponderados por personal. En una regresión entre ramas ponderada por personal, el coeficiente de esos pagos sobre el logaritmo de la brecha (valor agregado por ocupado de los grandes sobre el de los chicos) es 0,05 (error robusto 0,04), y 0,03 (0,04) con el tamaño medio de la rama y efectos fijos de división. Dentro de la rama, los pagos a terceros bajan 0,36 puntos de la producción por cada punto logarítmico de tamaño (0,07). Filas controladas del cuadro por rama y escala, que cubren 64 % de la producción. Fuente: elaboración propia con datos del Censo Nacional Económico 1974, cuadros 1 l) y 6 c) (INDEC).

La segunda explicación es que la rama venda poco al exterior. En 1973 la industria exportó 6,6 % de sus ventas, y 3,7 % sin alimentos, bebidas y tabaco, que reunían 59,5 % de las exportaciones industriales. Las ramas que exportan más tienen establecimientos más grandes y menos empleo en talleres, pero no una brecha por tamaño menor (tabla A20). El censo no publica las exportaciones por tamaño de establecimiento, así que la comparación es entre ramas y no dice nada sobre el taller que exporta.

| Exportaciones sobre ventas de la rama | Ramas | Valor agregado por ocupado, chico sobre grande | Empleo en establecimientos de hasta 10 (%) | Ocupados por establecimiento |
|:----------------|------:|-----------------:|-----------------:|--------------:|
| Menos de 0,5 % | 18 | 0,63 | 39 | 13 |
| De 0,5 % a 2 % | 23 | 0,47 | 19 | 18 |
| De 2 % a 5 % | 19 | 0,38 | 6 | 48 |
| 5 % y más | 21 | 0,50 | 17 | 41 |

: Tabla A20. Exportaciones y brecha por tamaño entre ramas, 1973. Las 81 ramas a cinco dígitos con exportaciones informadas y establecimientos de hasta 10 y de más de 100 ocupados; promedios ponderados por personal. En una regresión entre ramas ponderada por personal, el coeficiente del logaritmo de uno más el porcentaje exportado sobre el logaritmo de la brecha es 0,00 (error robusto 0,09); sin las ramas de alimentos, bebidas y tabaco, 0,20 (0,12). El cuadro de ventas y exportaciones se transcribió con lectura óptica y control por sumas: las exportaciones de las ramas suman 12.719.620 de los 12.719.811 del total impreso. Fuente: elaboración propia con datos del Censo Nacional Económico 1974, cuadros 1 l) y 12 a) (INDEC).

## El lado del capital entre industrias, 1973

Todas las medidas del trabajo mueven ocupados de un grupo a otro con el capital dado. No dicen si el capital estaba bien repartido entre las ramas, y los censos no lo traen. Sí traen la fuerza motriz instalada y el gasto en combustibles y energía eléctrica. Con esos dos indicadores se compara el reparto entre 26 industrias a tres dígitos con el de Estados Unidos en el mismo año, donde hay una estimación del capital (tabla A21). Como las unidades difieren, la comparación es de patrones y no de niveles.

El reparto del capital entre industrias se parece al de Estados Unidos: las industrias con más equipo por empleado allá son las de más fuerza motriz y más energía por ocupado acá (correlaciones de 0,82 y 0,95). Los desvíos respecto de ese patrón son algo más dispersos del lado del capital que del lado del trabajo, y no se relacionan con la protección de 1969 ni con la dependencia de insumos importados de 1950 (correlaciones de rangos entre −0,25 y 0,02). Tienen una forma: la relación entre la fuerza motriz por ocupado argentina y el equipo por empleado de Estados Unidos tiene pendiente 0,65, es decir que las industrias intensivas en capital (papel, química básica, siderurgia) usan menos capital por ocupado de lo que indica el patrón de Estados Unidos, y las livianas (cuero, muebles, calzado), más. Con la misma fórmula de la sección 4, reasignar el capital entre industrias con el trabajo fijo sumaría entre 5 % y 7 % del producto; la misma cuenta da entre 4 % y 5 % en Estados Unidos, de modo que buena parte es ruido de la medida. Para el trabajo las cifras son 4,8 % y 1,5 %. Con estos indicadores no aparece, entre ramas, una brecha del capital mayor que la del trabajo. La medida es demasiado tosca para descartarla, y no dice nada sobre el reparto del capital entre tamaños más allá de la fuerza motriz por ocupado de la tabla A11.

| | Argentina | Estados Unidos |
|:----------------------------------------------------------|------------:|------------:|
| *Correlación entre industrias con el patrón de Estados Unidos* | | |
| Fuerza motriz por ocupado (con equipo por empleado) | 0,82 | |
| Energía por ocupado | 0,95 | |
| Valor agregado por ocupado | 0,64 | |
| *Dispersión de los desvíos respecto de ese patrón (logaritmos)* | | |
| Valor agregado por ocupado | 0,32 | |
| Valor agregado por unidad de fuerza motriz (de equipo) | 0,58 | |
| Valor agregado por unidad de energía | 0,39 | |
| *Ganancia de reasignar un factor entre industrias, con el otro fijo (%)* | | |
| Trabajo | 4,8 | 1,5 |
| Capital: fuerza motriz (Argentina), equipo (Estados Unidos) | 6,9 | 4,9 |
| Capital implícito en el gasto de energía | 5,4 | |
| Capital: equipo y edificios | | 3,6 |

: Tabla A21. El capital entre industrias, 1973: fuerza motriz y energía frente a Estados Unidos. Las ramas del censo de 1974 (filas controladas del cuadro por rama y escala, 64 % de la producción y sin las plantas más grandes) se agregan a 26 industrias de la CIIU Rev. 2 a tres dígitos, sin tabaco ni refinación de petróleo. Para Estados Unidos, equipo, capital, energía, empleo, nómina y valor agregado de 1973 de la base NBER-CES (Becker, Gray y Marvakov, 2021), llevados a la misma clasificación con una correspondencia propia. Correlaciones y dispersiones ponderadas por el personal argentino, sobre logaritmos en desvíos respecto del promedio de cada país; las correlaciones de rangos son 0,68, 0,92 y 0,74. La dispersión compara, industria por industria, el desvío argentino con el de Estados Unidos. Los desvíos medidos con la fuerza motriz y con la energía tienen una correlación de 0,72. Ganancia: la del producto al reasignar un factor entre las 26 industrias con demanda y tecnología Cobb-Douglas y las participaciones de los factores de Estados Unidos (nómina sobre valor agregado por 1,5 para el trabajo), con el otro factor fijo; el capital implícito en la energía es el gasto de energía de cada industria argentina por la relación entre equipo y energía de la misma industria en Estados Unidos. Con las nueve divisiones del censo de 1985, que cubre toda la industria, la pendiente de la fuerza motriz por ocupado sobre el equipo por empleado de Estados Unidos es 0,51. Límites: la fuerza motriz no es todo el capital y pesa distinto en cada industria; el gasto de energía depende de precios que difieren entre países; las plantas más grandes, ausentes de las filas controladas, son las más intensivas en capital. Fuente: elaboración propia con datos del Censo Nacional Económico 1974, cuadro 1 l), y del Censo Nacional Económico 1985, cuadro 6 (INDEC), y de la base NBER-CES.

## La descomposición entre sectores

El aporte del traslado de trabajo entre sectores se mide con la descomposición de McMillan y Rodrik (2011):

$$\Delta y_t=\sum_i \theta_{i,t-k}\,\Delta y_{i,t}+\sum_i y_{i,t}\,\Delta\theta_{i,t}$$

donde $y$ es la productividad laboral agregada, $y_i$ la del sector $i$ y $\theta_i$ su participación en el empleo. El primer término es el crecimiento dentro de los sectores; el segundo, el cambio estructural. La dispersión entre sectores se resume con un índice de Theil: 0,09 en la Argentina de 1950, contra 0,42 en España y 0,61 en Italia, con 27,5 % del empleo argentino en el agro.

![Figura A3. Ocupados, establecimientos y ocupados por establecimiento en la industria manufacturera, censos de 1935 a 1993 (1935 = 100). Fuente: elaboración propia con datos de la BIICA (Kulfas y Salles, 2018).](figuras/figura3_empleo_establecimientos_tamanio.png){width=80%}

## El modelo de tamaño de establecimiento con prima salarial y freno

**Economía.** Hay una masa unitaria de personas con capacidad de gestión $z\ge 1$, distribuida según una Pareto de parámetro $k$ truncada en $z_{max}$. Quien dirige un establecimiento de $L$ personas, él incluido, produce $y=z^{1-\gamma}L^{\gamma}$ y paga a cada uno de sus $L-1$ asalariados el salario base $w$ si $L\le 11$ y $w\,(L/11)^{\omega}$ si $L>11$. La prima alcanza a todos los asalariados del establecimiento, de modo que hay establecimientos que se quedan en once personas para no pagarla. Una persona dirige si su beneficio, $y$ menos los salarios, es al menos $w$; si no, se emplea. Una proporción $\phi$ de los establecimientos está frenada: no puede pasar de 50 personas. Quedan fuera del freno los de capacidad mayor que la del establecimiento más chico que supera las 500 personas en la economía calibrada con Estados Unidos. El salario base $w$ iguala los asalariados demandados con las personas que eligen emplearse. No hay capital, entrada ni crecimiento: es un modelo estático de reparto.

**Solución.** La distribución de capacidades se aproxima con 2.500 puntos igualmente espaciados en logaritmos. Para cada salario base se resuelve la condición de primer orden del tamaño de cada establecimiento, y el salario base de equilibrio se busca por bisección. Los parámetros se buscan con el método de Nelder y Mead, con una tolerancia de 0,003 en $\omega$ y $\phi$; no se calculan errores estándar: cada censo da un punto.

**Calibración.** Con $\gamma$ fijo, $k$ y $z_{max}$ se eligen para reproducir, con la prima salarial de Estados Unidos ($\omega=0{,}058$, la elasticidad del salario al tamaño dentro de 449 industrias de la tabla A16) y sin freno, el reparto del empleo por tamaño de establecimiento y los empleados por establecimiento del Census of Manufactures de 1972 (tabla A22).

| Momento | Estados Unidos, 1972 | Modelo, $\gamma=0{,}71$ | Modelo, $\gamma=0{,}80$ |
|:--------------------------------------------------|----------:|----------:|----------:|
| Empleo en establecimientos de hasta 9 empleados (%) | 2,8 | 3,3 | 3,1 |
| Empleo en establecimientos de hasta 49 empleados (%) | 14,9 | 14,4 | 14,6 |
| Empleo en establecimientos de 50 a 499 empleados (%) | 43,3 | 43,5 | 43,5 |
| Empleo en establecimientos de 500 y más empleados (%) | 41,8 | 42,1 | 41,9 |
| Empleados por establecimiento | 57,7 | 57,2 | 57,6 |
| Parámetro $k$ de la distribución de capacidades | | 0,40 | 0,38 |
| Logaritmo de la capacidad máxima $z_{max}$ | | 17,7 | 18,8 |

: Tabla A22. Calibración del modelo con Estados Unidos, 1972. Dos parámetros y cinco momentos; las tres primeras participaciones no son independientes de la cuarta. En el modelo los estratos se cortan en 9, 50 y 500 asalariados, y se cuentan los establecimientos con al menos un asalariado. Fuente: elaboración propia con datos del Census of Manufactures de 1972 (U.S. Bureau of the Census, s. f.).

**Ejercicio por censo.** Para cada censo argentino se buscan $\omega$ y $\phi$ que reproducen el reparto del empleo en tres estratos. Para 1935, 1946 y 1954 el reparto es el de los obreros (Díaz Alejandro, 1970; tabla A15) y el modelo cuenta asalariados; para 1963, 1973 y 1984 es el de todo el personal de los cuadros por tamaño de los censos y el modelo cuenta a todas las personas. El censo de 1985 publica cinco clases de tamaño, así que para 1984 los cortes son 50 y 100 en lugar de 50 y 500; para comparar, 1973 se repite con esos cortes. El ajuste es exacto por construcción. Las tablas A23 y A24 dan el resultado y lo comparan con datos que no se usaron; la tabla A25, la pérdida de producto y la sensibilidad a $\gamma$.

| Censo | Estrato chico (%) | Estrato medio (%) | Estrato grande (%) | Prima implícita | Prima medida | Proporción frenada |
|:---------------------|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|
| 1935 | 41,0 | 37,7 | 21,3 | 0,18 |  | 0,46 |
| 1946 | 41,1 | 36,2 | 22,7 | 0,18 |  | 0,48 |
| 1954 | 42,0 | 32,6 | 25,4 | 0,18 |  | 0,54 |
| 1963 | 49,7 | 30,0 | 20,3 | 0,19 |  | 0,58 |
| 1973 | 41,3 | 33,8 | 24,9 | 0,16 | 0,16 | 0,45 |
| 1973, cortes de 1984 | 41,3 | 9,4 | 49,4 | 0,19 | 0,16 | 0,27 |
| 1984 | 45,7 | 10,7 | 43,7 | 0,23 | 0,23 | 0,21 |

: Tabla A23. Prima salarial y proporción de establecimientos frenados que el modelo deduce del reparto del empleo de cada censo, con $\gamma=0{,}71$. Las tres primeras columnas son el reparto del empleo que el modelo reproduce: establecimientos de hasta 50, de 51 a 500 y de más de 500 personas, salvo en las dos últimas filas, donde los estratos son de hasta 50, de 51 a 100 y de más de 100. Prima medida, que el ajuste no usa: elasticidad de la remuneración por ocupado al tamaño entre los establecimientos de 11 ocupados y más, con efectos fijos de división (sección sobre 1973-1993 de este apéndice); dentro de la rama, en 1973, también es 0,16 (tabla A11). Para 1935 y 1946 solo hay una medida entre ramas, no comparable: 0,04 y 0,06, contra 0,08 en 1973 (tabla A17). Fuente: elaboración propia.

| Censo | Tamaño medio, modelo | Tamaño medio, dato | Producto hasta 5, modelo | Producto hasta 5, dato | Producto más de 100, modelo | Producto más de 100, dato |
|:---------------------|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|
| 1935 | 13,8 | 12,3 | 0,51 |  | 1,23 |  |
| 1946 | 13,9 | 13,8 | 0,51 |  | 1,22 |  |
| 1954 | 14,0 | 9,4 | 0,51 |  | 1,22 |  |
| 1963 | 13,1 | 10,2 | 0,50 | 0,48 | 1,25 | 1,34 |
| 1973 | 15,1 | 12,1 | 0,53 | 0,35 | 1,19 | 1,39 |
| 1973, cortes de 1984 | 13,8 | 12,1 | 0,51 | 0,35 | 1,24 | 1,39 |
| 1984 | 12,2 | 12,6 | 0,47 | 0,26 | 1,33 | 1,61 |

: Tabla A24. Lo que el modelo implica frente a datos no usados en el ajuste, con $\gamma=0{,}71$. Tamaño medio: ocupados por establecimiento, con el dato de la BIICA, que en 1935 y 1946 cuenta obreros. Producto: valor agregado por ocupado de los establecimientos de hasta 5 y de más de 100 ocupados, relativo al promedio de la industria (tabla A5; los censos anteriores a 1963 no lo publican por tamaño). El modelo da entre 11 % y 14 % del empleo en establecimientos de hasta diez personas, contra 18 % a 30 % en los censos. Fuente: elaboración propia.

| Censo | Pérdida total (%) | Prima sola (%) | Prima implícita, 0,80 | Proporción frenada, 0,80 | Pérdida total, 0,80 (%) | Prima sola, 0,80 (%) |
|:---------------------|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|
| 1935 | 9,2 | 6,6 | 0,15 | 0,45 | 8,6 | 6,4 |
| 1946 | 9,1 | 6,3 | 0,15 | 0,48 | 8,5 | 6,2 |
| 1954 | 9,1 | 6,0 | 0,14 | 0,53 | 8,4 | 5,8 |
| 1963 | 10,5 | 7,0 | 0,15 | 0,57 | 9,8 | 6,9 |
| 1973 | 7,6 | 5,1 | 0,13 | 0,45 | 7,1 | 5,1 |
| 1973, cortes de 1984 | 8,7 | 7,2 | 0,16 | 0,27 | 8,3 | 7,1 |
| 1984 | 11,3 | 10,1 | 0,18 | 0,22 | 10,8 | 9,7 |

: Tabla A25. Pérdida de producto en el modelo y sensibilidad al parámetro de escala. Las dos primeras columnas usan $\gamma=0{,}71$ y las cuatro últimas, $\gamma=0{,}80$. La pérdida se mide respecto de la misma economía con la prima salarial de Estados Unidos y sin freno; la columna de la prima sola quita el freno y deja la prima implícita de cada censo. No es comparable término a término con la ganancia de la tabla A4, que mueve trabajo entre cinco clases de tamaño con el capital y la cantidad de establecimientos dados: en el modelo cambian también quiénes dirigen un establecimiento y cuántos hay. Fuente: elaboración propia.

**El parámetro de escala.** El reparto del empleo no alcanza para fijar $\gamma$: cuanto mayor es, menor es la prima salarial que hace falta para comprimir los tamaños en la misma medida. El modelo no tiene capital; si el capital se alquila y se ajusta, una función $z^{1-g}(k^{\nu}n^{1-\nu})^{g}$ equivale exactamente a una función solo con trabajo con $\gamma=g(1-\nu)/(1-g\nu)$. Guner, Ventura y Xu (2008) calibran $g=0{,}802$ y $\nu=0{,}406$ con el censo económico de Estados Unidos de 1997, lo que equivale a $\gamma=0{,}71$: es el valor que usa el cuerpo. Garicano, Lelarge y Van Reenen (2016) usan 0,80 en un modelo solo con trabajo: es el de la sensibilidad. Ninguno de los dos depende de un dato argentino. La tabla A26 repite el ejercicio para ocho valores. Una primera versión de este trabajo usó $\gamma=2/3$, que es $(\sigma-1)/\sigma$ con la elasticidad de la sección 4 y sin capital; el valor de base se cambió después de calcular la tabla, porque el de Guner, Ventura y Xu sale de una calibración con datos, y la tabla muestra los dos. Entre 0,71 y 0,80 la prima implícita va de 0,134 a 0,163 en 1973 (de 0,156 a 0,194 con los cortes de 1984), contra 0,16 medida, y de 0,185 a 0,234 en 1984, contra 0,23. El valor de $\gamma$ con el que la prima implícita iguala a la medida es 0,72 en 1973 (0,79 con los cortes de 1984) y 0,71 en 1984. Con los parámetros de la sección 4 y contando el capital ($\sigma=3$ y una participación del trabajo cercana a 0,7), la curvatura respecto del trabajo sería 0,47 con el capital fijo y 0,58 con el capital ajustable, y la prima implícita superaría a la medida. Dos resultados casi no dependen de $\gamma$: la proporción frenada, que cambia a lo sumo tres centésimas, y la pérdida de producto con la prima sola, que con $\gamma$ entre 2/3 y 0,85 es de 5 % en 1973 y de 9 % a 10 % en 1984.

| $\gamma$ | Origen del valor | Prima implícita, 1973 | Prima implícita, 1973 con los cortes de 1984 | Prima implícita, 1984 | Proporción frenada, 1946 | Proporción frenada, 1963 |
|------:|:------------------------------|--------:|----------:|--------:|--------:|--------:|
| 0,467 | Sección 4, capital fijo | 0,234 | 0,292 | 0,358 | 0,50 | 0,58 |
| 0,583 | Sección 4, capital ajustable | 0,200 | 0,244 | 0,298 | 0,49 | 0,58 |
| 0,667 | Valor inicial de este trabajo | 0,175 | 0,211 | 0,256 | 0,49 | 0,58 |
| 0,706 | Guner, Ventura y Xu (2008): valor del cuerpo | 0,163 | 0,194 | 0,234 | 0,48 | 0,58 |
| 0,750 | Valor intermedio | 0,150 | 0,177 | 0,211 | 0,48 | 0,58 |
| 0,791 | 0,85 con capital ajustable | 0,137 | 0,160 | 0,190 | 0,48 | 0,57 |
| 0,800 | Garicano, Lelarge y Van Reenen (2016): sensibilidad | 0,134 | 0,156 | 0,185 | 0,48 | 0,57 |
| 0,850 | Sin ajustar por el capital | 0,118 | 0,136 | 0,159 | 0,47 | 0,57 |
| | Prima medida con salarios | 0,16 | 0,16 | 0,23 | | |

: Tabla A26. Prima salarial implícita y proporción de establecimientos frenados según el parámetro de escala. Para cada valor de $\gamma$ se vuelve a calibrar el modelo con Estados Unidos y se repite el ejercicio por censo. Se informan tres decimales porque varios valores caen en el borde del redondeo; la búsqueda tiene una tolerancia de 0,003. La fila de 0,791 supone que el capital pesa un tercio en el compuesto de capital y trabajo. El ajuste de la calibración con Estados Unidos mejora a medida que $\gamma$ sube. Fuente: elaboración propia.

**Qué muestran las escalas finas de 1973.** Un freno en un tamaño fijo dejaría dos marcas en las escalas del censo de 1974: una concentración de establecimientos en ese tamaño y un producto por ocupado alto ahí. No aparece ninguna. En el cuadro 3 i), que está completo, cada escala de entre 6 y 1.000 ocupados tiene entre 0,93 y 1,10 veces los establecimientos que predicen sus dos vecinas, una vez corregido el ancho. Dentro de la rama, el producto por ocupado sube sin saltos desde los talleres de 2 a 5 ocupados hasta las plantas de 1.000. Tampoco hay una marca en los once, donde el modelo inicia la prima. El freno y el umbral del modelo representan costos crecientes; no son escalones observados en 1973. A la transcripción del cuadro por rama y escala le faltan filas (la de 11 a 15 ocupados en 33 ramas); sin ella las elasticidades casi no cambian.

## El producto por ocupado según el tamaño: la Argentina y Japón

La brecha de producto por ocupado entre el taller y la planta grande no distingue a la Argentina de Japón: el establecimiento japonés de cuatro a nueve trabajadores producía en 1955 por trabajador 0,47 del promedio, y el argentino de hasta cinco ocupados, 0,48 en 1963. Lo que las distingue es el crecimiento. En Japón el producto por trabajador creció entre 9 % y 13 % por año en todos los tamaños, y el establecimiento más chico conservó su posición relativa. En la Argentina la tasa sube con el tamaño, de 1,7 % por año en los establecimientos de hasta cinco ocupados a 4,8 % en los de más de cien, y el más chico bajó de 0,48 a 0,36 del promedio (tabla A27).

| País y tamaño | Relativo al promedio, año inicial | Relativo al promedio, año final | Crecimiento real anual (%) |
|---|---|---|---|
| **Japón, 1955-1962** | | | |
| 4 a 9 trabajadores | 0,47 | 0,48 | 11,3 |
| 10 a 29 | 0,58 | 0,62 | 11,8 |
| 30 a 99 | 0,79 | 0,81 | 11,2 |
| 100 a 299 | 1,13 | 1,03 | 9,3 |
| 300 a 999 | 1,52 | 1,33 | 8,6 |
| 1.000 y más | 1,68 | 1,89 | 12,7 |
| Promedio | 1,00 | 1,00 | 10,8 |
| **Argentina, 1963-1973** | | | |
| Hasta 5 ocupados | 0,48 | 0,36 | 1,7 |
| 6 a 10 | 0,61 | 0,53 | 3,3 |
| 11 a 50 | 0,88 | 0,73 | 2,8 |
| 51 a 100 | 1,12 | 1,03 | 3,8 |
| Más de 100 | 1,34 | 1,36 | 4,8 |
| Total | 1,00 | 1,00 | 4,7 |

: Tabla A27. Valor agregado por trabajador según el tamaño del establecimiento, Japón (1955-1962) y Argentina (1963-1973). Japón: miles de yenes de 1975 por trabajador; se toma 1962 como año final porque desde 1963 la clase más chica de la fuente incluye a los establecimientos de uno a tres trabajadores. Argentina: valor agregado censal neto de impuestos internos por ocupado, deflactado con el deflactor implícito del valor agregado manufacturero de la GGDC 10-Sector Database; por la definición del valor agregado, el relativo de 1973 difiere en una centésima del de la tabla A5. El personal de 1963 se ajusta a los establecimientos que informaron valor agregado; sin ese ajuste, el crecimiento de los establecimientos de hasta cinco ocupados es 2,8 % por año. El mismo deflactor se aplica a todos los tamaños. Fuente: elaboración propia con datos de Kaneda (1980, tabla 11) y de los censos económicos de 1964 y 1974 (INDEC).

## Cuántos establecimientos perduraron: del censo de 1954 al de 1994

El censo de 1994 clasifica las unidades de la industria por el año en que iniciaron sus actividades, y el de 1954, por el año de fundación. Las unidades que en 1993 declaran haberse iniciado hasta 1955 son 2.744 y equivalen a 1,9 % de los 146.776 establecimientos con año de fundación del censo de 1954; la proporción es casi la misma en las tres camadas (tabla A28). Las que perduraron son grandes: 99 puestos por unidad las iniciadas antes de 1936. Y la población se renovó: 80 % de las unidades de 1993, con 54 % de los puestos, se inició después de 1975. Entre 1946 y 1954 la proporción equivalente es de 64 % a 70 % en siete años y medio, una salida de alrededor de 5 % por año; entre 1954 y 1993 la salida implícita es cercana a 10 % por año.

| Inicio de actividades | Establecimientos, censo de 1954 | Unidades, censo de 1994 | Proporción (%) | Puestos por unidad, 1993 |
|---|---|---|---|---|
| Antes de 1936 | 29.236 | 560 | 1,9 | 99,0 |
| 1936-1945 | 26.427 | 448 | 1,7 | 57,2 |
| 1946-1955 | 91.113 | 1.736 | 1,9 | 37,3 |
| Hasta 1955 | 146.776 | 2.744 | 1,9 | 53,2 |
| 1956-1975 | | 15.521 | | 20,0 |
| 1976-1993 | | 71.423 | | 7,6 |

: Tabla A28. Unidades de la industria en 1993 según el año de inicio de actividades, frente a los establecimientos del censo de 1954 del mismo período de fundación. La proporción es una aproximación de la supervivencia y tiene tres reservas, que la sesgan hacia abajo: el censo de 1954 contó, con empadronamiento previo, unos 52.000 establecimientos fundados entre 1951 y julio de 1954, de dos obreros en promedio; el año del censo de 1994 es el del inicio de actividades en la unidad relevada, de modo que una mudanza o un cambio de titular lo reinician; y los dos censos no cubren las mismas unidades. Se excluyen 5.052 establecimientos de 1954 y 400 unidades de 1993 sin año declarado. Fuente: elaboración propia con datos del censo industrial de 1954 y del Censo Nacional Económico 1994, serie C n.º 1, cuadro 8 (INDEC).

## La cobertura del censo de 1954 frente al de 1950

El censo de 1950 contó 83.370 establecimientos y el de 1954, 151.828. Parte de ese salto es de medición. El censo de 1954 declara el mismo criterio que los de 1948 y 1950 para definir un establecimiento, pero cambió la forma de buscarlos: hubo un empadronamiento previo, con censadores que los localizaron en el terreno, lo que mejora la captación de los talleres chicos y nuevos. Su cuadro de año de fundación permite acotar el efecto (tabla A29). De los establecimientos que encontró, 94.913 declaran haberse fundado hasta 1950. Los 83.370 del censo de 1950 no pudieron llegar todos a 1954: con la salida de alrededor de 5 % por año que surge de comparar los censos de 1946 y 1954, quedarían entre 67.700 y 70.600. El censo de 1954 encontró entonces al menos entre 24.400 y 27.200 establecimientos que ya existían en 1950 y que ese censo no había contado, entre 36 % y 40 % del salto. Es una cota inferior, porque los establecimientos jóvenes cierran más que el promedio. Por lo mismo, el tamaño medio de 1954 no es comparable con el de 1950: baja de 11,1 a 7,0 obreros por establecimiento, y a 9,5 si se dejan de lado los fundados desde 1951.

| | Establecimientos | Obreros | Obreros por establecimiento |
|---|---|---|---|
| Censo de 1950 | 83.370 | 923.824 | 11,1 |
| Censo de 1954, total | 151.828 | 1.055.496 | 7,0 |
| Fundados hasta 1950 | 94.913 | 890.481 | 9,4 |
| Fundados de 1951 a julio de 1954 | 51.863 | 107.004 | 2,1 |
| Sin año de fundación | 5.052 | 58.011 | 11,5 |
| Aumento entre los dos censos | 68.458 | | |
| De los de 1950, activos en 1954 (estimación) | 67.700 a 70.600 | | |
| Existentes en 1950 y no contados ese año (mínimo) | 24.400 a 27.200 | | |
| Como proporción del aumento (%) | 36 a 40 | | |

: Tabla A29. Establecimientos y obreros de los censos industriales de 1950 y 1954, y cota inferior de los establecimientos que el censo de 1950 no contó. La estimación de los activos en 1954 aplica a los establecimientos de 1950 la salida anual que surge de comparar los fundados hasta 1945 presentes en el censo de 1954 con el total del censo de 1946: entre 64 % y 70 % en siete años y medio, según se sumen o no los establecimientos de 1954 sin año de fundación. Fuente: elaboración propia con datos de los censos industriales de 1946, 1950 y 1954 (INDEC).

## La medida con escalas de tamaño más finas, 1973

La ganancia entre cinco clases de tamaño es un piso porque no ve lo que pasa dentro de cada clase. El cuadro por rama y escala del censo de 1974 permite ver cuánto sube con grupos más finos (tabla A30). Con las mismas filas, pasar de cinco clases a quince escalas eleva la ganancia de 6,1 % a 8,5 % en toda la industria, y de 3,4 % a 5,4 % dentro de cada rama a cinco dígitos. El piso queda corto en 40 % a 60 % solo por el ancho de las clases. La comparación muestra además que cerca de la mitad de la brecha por tamaño de toda la industria es composición de ramas: las plantas grandes están en ramas de producto por ocupado más alto.

| Grupos | Cantidad | Ganancia (%) |
|---|---|---|
| Toda la industria, 5 clases de tamaño | 5 | 6,1 |
| Toda la industria, 15 escalas | 15 | 8,5 |
| Dentro de cada rama, 5 clases de tamaño | 141 ramas | 3,4 |
| Dentro de cada rama, 15 escalas | 149 ramas | 5,4 |

: Tabla A30. Ganancia de igualar el producto marginal del trabajo en 1973 según el detalle de los grupos de tamaño. Filas controladas del cuadro por rama y escala del censo de 1974: 1.024 celdas de 156 ramas, con 64 % del personal y sin las plantas más grandes; por eso la ganancia con cinco clases es 6,1 % y no el 8,6 % del censo completo (tabla A4). La ganancia dentro de las ramas se agrega con el peso de cada rama en el valor agregado; entran las ramas con dos o más grupos. Mismos parámetros que en el cuerpo. Fuente: elaboración propia con datos del Censo Nacional Económico 1974 (INDEC).
