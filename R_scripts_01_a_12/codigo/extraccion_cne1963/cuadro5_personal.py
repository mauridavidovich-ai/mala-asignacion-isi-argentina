# Censo Nacional Economico 1963/64 (INDEC), industria manufacturera.
# Los cuadros por escala de ocupacion ocupan una pagina por region y se copiaron
# a mano desde la imagen de la pagina; no hizo falta reconocimiento optico.
# Fuentes (biblioteca del INDEC):
#   1c1963_6.pdf (4a parte, total del pais): cuadro 5, pags. 157-158 del PDF
#       (Capital Federal y partidos del Gran Buenos Aires); cuadro 14, pag. 273.
#   1c1963_5.pdf (3a parte, resto del pais): cuadro 5, pag. 29; cuadro 14, pag. 75.
# Control: cada columna suma exactamente el total impreso de su region, y las tres
# regiones suman el total del pais (personal 1.320.117; valor agregado 539.436.143).
# Dos cifras con un digito ilegible se obtuvieron por diferencia con el total y
# coinciden con los digitos legibles (Capital, escala 15; resto del pais, escala 18).
# Correr:  python3 cuadro5_personal.py ; python3 cuadro14_valor_agregado.py
# Cuadro 5, CNE 1963/64: establecimientos, varones, mujeres por escala (clase C)
cap = {3:(5044,4968,76),4:(15736,39767,8184),5:(4747,27941,7788),6:(1644,15854,5114),7:(1420,20918,7165),
 8:(586,13152,4458),9:(437,12849,5486),10:(256,10656,3939),11:(166,8672,3368),12:(128,8198,3243),
 13:(161,14171,5335),14:(99,12026,5478),15:(92,16072,5941),16:(34,8497,3044),17:(23,6787,3483),
 18:(19,8340,2425),19:(11,5909,2036),20:(7,4515,2036),21:(16,15858,3704),22:(3,3807,1181),23:(3,5910,1734)}
gba = {3:(7493,7423,70),4:(15914,42134,5978),5:(4175,25886,4836),6:(1378,14668,2595),7:(1067,17574,3290),
 8:(459,11221,2488),9:(352,11585,3151),10:(215,9536,2701),11:(137,7834,1938),12:(129,8942,2463),
 13:(171,15913,5006),14:(80,10557,3128),15:(79,14958,4371),16:(60,16503,4479),17:(28,8730,3824),
 18:(33,14076,4489),19:(14,6807,3375),20:(14,10521,2048),21:(10,11096,1493),22:(8,11553,1801),23:(9,21173,1654)}
prov = {3:(19884,19672,212),4:(44916,120080,13866),5:(8856,56142,8329),6:(2369,25746,3802),7:(1766,29891,4143),
 8:(753,19482,2784),9:(599,21169,3648),10:(320,14973,3063),11:(197,12208,1928),12:(173,12779,2313),
 13:(234,23596,4323),14:(122,18051,2875),15:(115,22616,4808),16:(55,16685,2403),17:(33,11528,2729),
 18:(30,12892,2218),19:(20,9814,1081),20:(13,9622,1207),21:(15,16530,764),22:(9,11944,234),23:(8,18908,1752),24:(7,31377,1977)}
tot = {'cap':(30632,264867,85218),'gba':(31825,298690,65178),'prov':(80494,535705,70459)}
if __name__=='__main__':
    for n,d in [('cap',cap),('gba',gba),('prov',prov)]:
        s=[sum(v[k] for v in d.values()) for k in range(3)]
        print(n,s,tot[n],[a-b for a,b in zip(s,tot[n])])
    print('pais', [sum(tot[n][k] for n in tot) for k in range(3)], (142966,1099262,220855))
