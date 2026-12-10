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
# Cuadro 14, CNE 1963/64: establecimientos y valor agregado (miles de m$n) por escala (clase C)
cap = {3:(4593,1251827),4:(14693,12066889),5:(4579,10115951),6:(1639,6830122),7:(1377,10193139),8:(589,7910627),
 9:(432,8169104),10:(252,6191887),11:(164,5837812),12:(131,6452264),13:(160,9977693),14:(99,10285314),
 15:(88,None),16:(35,6005906),17:(23,4580012),18:(20,6014030),19:(11,3162802),20:(7,2560391),21:(16,13435415),
 22:(3,1945944),23:(3,2395473),99:(15,38881)}
gba = {3:(6223,1527013),4:(13953,8999783),5:(4071,7635819),6:(1303,5459842),7:(1028,7868124),8:(450,6021001),
 9:(349,6610548),10:(214,5933194),11:(135,4620281),12:(129,6302615),13:(173,12058801),14:(80,7505383),
 15:(80,13725469),16:(60,10914369),17:(28,5676662),18:(33,8462545),19:(14,5127792),20:(14,5749850),
 21:(10,14802247),22:(8,8768954),23:(9,14702373),99:(21,954870)}
prov = {3:(17041,3197138),4:(40916,20543747),5:(8369,13944690),6:(2271,7902317),7:(1719,10249401),8:(748,8202603),
 9:(609,9143205),10:(310,6966331),11:(205,6265180),12:(171,6694001),13:(239,15510025),14:(118,10230488),
 15:(121,12838671),16:(54,10778227),17:(36,7751617),18:(28,None),19:(24,11343573),20:(14,6464896),
 21:(16,8641018),22:(10,11131962),23:(8,12251833),24:(7,15115588),99:(54,198433)}
tot = {'cap':(28929,147106152),'gba':(28385,169427535),'prov':(73088,222902456)}
def fill():
    out={}
    for n,d in [('cap',cap),('gba',gba),('prov',prov)]:
        d=dict(d); miss=[k for k,v in d.items() if v[1] is None]
        resto=tot[n][1]-sum(v[1] for v in d.values() if v[1] is not None)
        for k in miss: d[k]=(d[k][0],resto)
        out[n]=(d,miss,resto)
    return out
if __name__=='__main__':
    for n,(d,miss,resto) in fill().items():
        print(n,'estab',sum(v[0] for v in d.values())-tot[n][0],'celda por diferencia',miss,resto)
    print(sum(tot[n][1] for n in tot), 539436143, sum(tot[n][0] for n in tot),130402)
