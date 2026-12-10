import re
old=open('paper_antes_de_reescribir.md',encoding='utf-8').read(); body=open('cuerpo_nuevo.md',encoding='utf-8').read(); ap=open('apendice_nuevo.md',encoding='utf-8').read()
i=old.index("\\newpage\n\n```{=openxml}\n<w:p><w:r><w:br w:type=\"page\"/></w:r></w:p>\n```\n\n# Referencias")
s=body.rstrip("\n")+"\n\n"+old[i:]
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
rep("Gatto, F., Gutman, G. y Yoguel, G. (1988). *Reestructuración","Galiani, S. y Porto, G. G. (2010). Trends in tariff reforms and in the structure of wages. *Review of Economics and Statistics*, 92(3), 482-494.\n\nGatto, F., Gutman, G. y Yoguel, G. (1988). *Reestructuración")
rep("INDEC (varios años). Censo Industrial de 1935","Hsieh, C.-T. y Klenow, P. J. (2014). The life cycle of plants in India and Mexico. *Quarterly Journal of Economics*, 129(3), 1035-1084.\n\nINDEC (varios años). Censo Industrial de 1935")
rep("Our World in Data (2025). *Life expectancy","Nogués, J. J. (1986). *The nature of Argentina's policy reforms during 1976-81* (World Bank Staff Working Paper 765). Banco Mundial.\n\nOur World in Data (2025). *Life expectancy")
rep("Restuccia, D. y Rogerson, R. (2017). The causes","Rajan, R. G. y Zingales, L. (1998). Financial dependence and growth. *American Economic Review*, 88(3), 559-586.\n\nRestuccia, D. y Rogerson, R. (2017). The causes")
rep("| Insumos importados | CEPAL (1959), anexo I: matriz de insumo-producto, 15 sectores industriales | 1950 |",
    "| Insumos importados | CEPAL (1959), anexo I: matriz de insumo-producto, 15 sectores industriales | 1950 |\n| Ramas por escala de ocupación | Censo Nacional Económico 1974, cuadro por rama a cinco dígitos y dieciséis escalas | 1973 |\n| Explicaciones | Rajan y Zingales (1998), dependencia de financiamiento; Nogués (1986), aranceles; Belini (2014), crédito del Banco Industrial | 1944-1977 |\n| Obreros por tamaño de establecimiento | Díaz Alejandro (1970), tablas 90 y 135 del apéndice estadístico, a partir de los censos industriales | 1935-1954 |\n| Sueldos y salarios por rama y por grupo de industria | Censos industriales de 1935 (cuadro 3), 1946 (cuadros 2 y 3), 1950 (cuadro 2) y 1954 (cuadro 1) | 1935-1954 |")
rep("Easterly, W. y Fischer, S. (1995).","Díaz Alejandro, C. F. (1970). *Essays on the economic history of the Argentine Republic*. Yale University Press.\n\nEasterly, W. y Fischer, S. (1995).")
rep("Timmer, M. P., de Vries","Schvarzer, J. (1996). *La industria que supimos conseguir. Una historia político-social de la industria argentina*. Planeta.\n\nTimmer, M. P., de Vries")
rep("Schvarzer, J. (1996).","Rougier, M. (2012). *La economía del peronismo. Una perspectiva histórica*. Sudamericana.\n\nSchvarzer, J. (1996).")
rep("Medir la reducción de aranceles de cada rama y cruzarla con el cambio de la brecha por tamaño queda para un trabajo posterior.",
    "Una primera prueba con los aranceles de 1976 y 1977 no encuentra relación con el cambio del tamaño medio de las ramas (tabla A12). Por división, la brecha por tamaño baja en todas entre 1984 y 1993, sin relación clara con la protección previa (tabla A18). Medir por rama la apertura de 1989-1991, que no se revirtió, queda para un trabajo posterior.")
rep("Bolt, J. y van Zanden, J. L. (2024). Maddison-style estimates of the evolution of the world economy: A new 2023 update. *Journal of Economic Surveys*.",
    "Bolt, J. y van Zanden, J. L. (2025). Maddison-style estimates of the evolution of the world economy: A new 2023 update. *Journal of Economic Surveys*, 39(2), 631-671.")
rep("Bolt y van Zanden (2024) y Ou","Bolt y van Zanden (2025) y Ou")
rep("*Development strategies in semi-industrial economies*. Johns Hopkins University Press.","*Development strategies in semi-industrial economies* (pp. 83-122). Johns Hopkins University Press.")
rep("Las clases de Estados Unidos son de 1 a 4, 5 a 9, 10 a 49, 50 a 99 y 100 y más empleados. Fuente:",
    "Las clases de Estados Unidos son de 1 a 4, 5 a 9, 10 a 49, 50 a 99 y 100 y más empleados. En la Argentina el personal es el ocupado a la fecha de cada relevamiento (setiembre de 1974 para el censo de 1974), no el promedio del año al que se refiere el valor agregado: para 1973 el censo da 1.525.221 ocupados, y Gatto, Gutman y Yoguel (1988), con el promedio anual de asalariados más el personal no remunerado, 1.364.300. Fuente:")
rep("McMillan, M. y Rodrik, D. (2011).","Lucas, R. E., Jr. (1978). On the size distribution of business firms. *Bell Journal of Economics*, 9(2), 508-523.\n\nMcMillan, M. y Rodrik, D. (2011).")
rep("Gatto, F., Gutman, G. y Yoguel, G. (1988).","Garicano, L., Lelarge, C. y Van Reenen, J. (2016). Firm size distortions and the productivity distribution: Evidence from France. *American Economic Review*, 106(11), 3439-3479.\n\nGatto, F., Gutman, G. y Yoguel, G. (1988).")
rep("Katz, J. y Kosacoff, B. (1989).","Kaneda, H. (1980). *Development of small and medium enterprises and policy response in Japan: An analytical survey* (Studies in Employment and Rural Development 52). Banco Mundial.\n\nKatz, J. y Kosacoff, B. (1989).")
rep("los achicaron más que el resto","los redujeron más que el resto")
s=s.rstrip("\n")+"\n\n"+ap
open('paper.md','w',encoding='utf-8').write(s)
