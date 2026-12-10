# =============================================================================
# Proyecto final Macro III (MAE UCEMA) - Mauricio Davidovich
# Paso 9: brechas ENTRE JURISDICCIONES dentro de cada grupo de industria,
#         censos de 1946, 1954 (datos de 1953) y 1963
# Datos (transcripciones propias, en datos/):
#   censo1946_jurisdiccion_grupo.csv   censo industrial de 1946, cuadros 19 a 67
#   censo1954_jurisdiccion_grupo.csv   censo industrial de 1954, cuadros por jurisdiccion
#   cne1963_jurisdiccion_agrupacion.csv  censo economico 1963/64, resultados
#        generales, cuadro 3 (24 jurisdicciones x 20 agrupaciones de la CIIU)
# Medidas (iguales en los tres censos):
#   (a) solo trabajo: cuanto subiria el producto del grupo si el trabajo se
#       reasignara entre jurisdicciones hasta igualar su producto marginal, con
#       el capital fijo;
#   (b) trabajo y capital, al estilo de Hsieh y Klenow, con la fuerza motriz
#       instalada (HP) como capital. Cada celda jurisdiccion-grupo se trata como
#       una "planta": con datos agrupados la ganancia es una cota inferior.
# Avisos de comparabilidad:
#   - 1946 y 1953: personal = empleados y obreros; valor agregado del censo.
#   - 1963: el volumen no publica valor agregado por jurisdiccion y agrupacion.
#     Se usa productos elaborados menos materia prima menos combustibles, que
#     supera al valor agregado censal en un 10 % en el total del pais. El
#     personal publicado es del 30-4-1964, fecha con mucha estacionalidad; se
#     usa un equivalente anual armado con las horas obrero de 1963 (ver abajo).
#     Las celdas con uno o dos establecimientos estan reservadas y quedan
#     afuera. Solo cubre la clase C (96 % del personal).
#   - La fuerza motriz de 1963 suma motores primarios y electricos (en 1946 y
#     1953, primarios y electricos a corriente comprada): la medida (b) no es
#     estrictamente comparable entre 1963 y los otros dos censos.
#   - La Patagonia austral va junta en una sola unidad (22 unidades).
# =============================================================================

library(ggplot2)
dir.create("resultados", showWarnings = FALSE)
austral <- c("Chubut", "Comodoro Rivadavia", "Santa Cruz", "Tierra del Fuego")

viejo <- function(archivo) {
  d <- read.csv(archivo); d <- d[d$grupo != "TOTAL MANUFACTURERAS", ]
  data.frame(unidad = d$jurisdiccion, grupo = d$grupo, estab = d$estab, pers = d$empleados + d$obreros,
             pers_alt = d$empleados + d$obreros, hp = d$hp_primarios + d$hp_elec_comprada, va = d$va)
}
grupo63 <- c("20" = "alimentos", "21" = "alimentos", "22" = "tabaco", "23" = "textiles", "24" = "confecciones", "25" = "madera",
             "26" = "madera", "27" = "papel", "28" = "imprenta", "29" = "cuero", "30" = "caucho", "31" = "quimicos",
             "32" = "petroleo", "33" = "piedras", "34" = "metales", "35" = "metales", "36" = "vehiculos", "37" = "electrica",
             "38" = "vehiculos", "39" = "varios")
d63 <- read.csv("datos/cne1963_jurisdiccion_agrupacion.csv", encoding = "UTF-8")
d63$jurisdiccion <- chartr("\u00e1\u00e9\u00ed\u00f3\u00fa", "aeiou", d63$jurisdiccion)
d63 <- d63[d63$agrupacion != "total" & d63$dato_reservado == 0 &
           !d63$jurisdiccion %in% c("Total del pais", "Partidos del Gran Buenos Aires", "Demas partidos de Buenos Aires"), ]
aj <- ifelse(d63$establecimientos_1964 > 0, d63$establecimientos_1963 / d63$establecimientos_1964, 0)
# Personal de 1963 en equivalente anual: el recuento del 30-4-1964 cae en plena cosecha en unas provincias y fuera
# de zafra en otras (las horas por obrero van de unas 1.000 en la alimentacion de Mendoza a mas de 3.000 en la de
# Tucuman). Obreros = horas trabajadas en 1963 / horas por obrero del total del pais; empleados = los del 30-4-1964.
horas <- as.numeric(d63$horas_obrero_centenares) * 100
h_medio <- sum(horas) / sum(d63$obreros_1964 * aj)
d63 <- data.frame(unidad = d63$jurisdiccion, grupo = unname(grupo63[as.character(d63$agrupacion)]), estab = d63$establecimientos_1963,
                  pers = (d63$personal_1964 - d63$obreros_1964) * aj + horas / h_medio, pers_alt = as.numeric(d63$personal_1964) * aj,
                  hp = d63$hp_motores_primarios + d63$hp_motores_electricos,
                  va = as.numeric(d63$productos_elaborados) - d63$materia_prima - d63$combustibles_y_lubricantes)
censos <- list("1946" = viejo("datos/censo1946_jurisdiccion_grupo.csv"), "1953" = viejo("datos/censo1954_jurisdiccion_grupo.csv"), "1963" = d63)
censos <- lapply(censos, function(d) { d$unidad[d$unidad %in% austral] <- "Patagonia austral"
  aggregate(cbind(estab, pers, pers_alt, hp, va) ~ unidad + grupo, data = d, FUN = sum) })

# Participacion del salario de Estados Unidos por grupo (NBER-CES, 1958-1993), x 1,5
arch_nber <- "datos/nberces5818v1_s1987.csv"
if (!file.exists(arch_nber)) download.file("https://data.nber.org/nberces/nberces5818v1/nberces5818v1_s1987.csv", arch_nber, mode = "wb")
n <- read.csv(arch_nber); n <- n[n$year >= 1958 & n$year <= 1993, ]
mapa <- c("20" = "alimentos", "21" = "tabaco", "22" = "textiles", "23" = "confecciones", "24" = "madera", "25" = "madera",
          "26" = "papel", "27" = "imprenta", "28" = "quimicos", "29" = "petroleo", "30" = "caucho", "31" = "cuero",
          "32" = "piedras", "33" = "metales", "34" = "metales", "35" = "vehiculos", "37" = "vehiculos", "36" = "electrica",
          "38" = "varios", "39" = "varios")
n$grupo <- unname(mapa[as.character(n$sic %/% 100)])
us <- aggregate(cbind(pay, vadd) ~ grupo, data = n, FUN = sum)
beta <- setNames(pmin(1.5 * us$pay / us$vadd, 0.95), us$grupo)
sigma <- 3; rho <- (sigma - 1) / sigma

medir <- function(d, etiqueta, grupos = sort(unique(d$grupo))) {
  filas <- data.frame()
  for (g in grupos) {
    x <- d[d$grupo == g & d$pers > 0 & d$va > 0, ]; b <- beta[g]
    if (nrow(x) < 2) next
    w <- x$va / sum(x$va); l <- x$pers / sum(x$pers); r <- log(w / l)
    desvio <- sqrt(sum(l * (r - sum(l * r))^2))
    lo <- (w / l^(b * rho))^(1 / (1 - b * rho)); lo <- lo / sum(lo)
    gan_l <- sum(w / l^(b * rho) * lo^(b * rho))^(1 / rho) - 1
    y <- x[x$hp > 0, ]; a <- 1 - b
    tfpr <- y$va / (y$hp^a * y$pers^b); tfpr_m <- sum(y$va) / (sum(y$hp)^a * sum(y$pers)^b)
    A <- y$va^(sigma / (sigma - 1)) / (y$hp^a * y$pers^b)
    razon <- sum((A * tfpr_m / tfpr)^(sigma - 1))^(1 / (sigma - 1)) / sum(A^(sigma - 1))^(1 / (sigma - 1))
    lt <- log(tfpr / tfpr_m); pv <- y$va / sum(y$va)
    filas <- rbind(filas, data.frame(censo = etiqueta, grupo = g, unidades = nrow(x), personal = round(sum(x$pers)), valor_agregado = sum(x$va),
               participacion_trabajo = round(b, 2), desvio_va_por_ocupado = round(desvio, 3), ganancia_trabajo_pct = round(100 * gan_l, 1),
               desvio_tfpr = round(sqrt(sum(pv * (lt - sum(pv * lt))^2)), 3), ganancia_hk_pct = round(100 * (1 / razon - 1), 1),
               gl = gan_l, gh = 1 / razon - 1))
  }
  th <- filas$valor_agregado / sum(filas$valor_agregado); el <- filas$personal / sum(filas$personal)
  b <- beta[filas$grupo]; lo <- th * b / sum(th * b)
  resumen <- data.frame(caso = etiqueta, unidades = length(unique(d$unidad)), grupos = nrow(filas),
    desvio_dentro = round(sum(el * filas$desvio_va_por_ocupado), 3),
    ganancia_trabajo_entre_jurisdicciones = round(100 * (exp(sum(th * log(1 + filas$gl))) - 1), 1),
    ganancia_trabajo_entre_grupos = round(100 * (exp(sum(th * b * log(lo / el))) - 1), 1),
    ganancia_hk_trabajo_y_capital = round(100 * (exp(sum(th * log(1 + filas$gh))) - 1), 1),
    personal = round(sum(filas$personal)))
  list(filas = filas[, !names(filas) %in% c("gl", "gh")], resumen = resumen)
}
res <- lapply(names(censos), function(a) medir(censos[[a]], a))
tabla17 <- do.call(rbind, lapply(res, `[[`, "filas"))
cat("\n=== TABLA 17. Brechas entre jurisdicciones dentro de cada grupo de industria ===\n"); print(tabla17, row.names = FALSE)

# Variantes: sin los grupos mas afectados por el secreto estadistico (tabaco, petroleo, varios), sin la
# Patagonia austral, y 1963 con el personal del 30-4-1964 en lugar del equivalente anual
sin <- function(d, g = character(0), u = character(0)) d[!d$grupo %in% g & !d$unidad %in% u, ]
alt63 <- transform(censos[["1963"]], pers = pers_alt)
tabla18 <- rbind(do.call(rbind, lapply(res, `[[`, "resumen")),
  do.call(rbind, lapply(names(censos), function(a) medir(sin(censos[[a]], g = c("tabaco", "petroleo", "varios")), paste(a, "sin tabaco, petroleo ni varios"))$resumen)),
  do.call(rbind, lapply(names(censos), function(a) medir(sin(censos[[a]], u = "Patagonia austral"), paste(a, "sin Patagonia austral"))$resumen)),
  medir(alt63, "1963 con el personal del 30-4-1964")$resumen)
cat("\n=== TABLA 18. Resumen por censo (ganancias en porcentaje del producto industrial) ===\n"); print(tabla18, row.names = FALSE)

# Indice de valor agregado por ocupado de cada jurisdiccion, a igual composicion por grupos (pais = 1)
indice <- function(d, etiqueta) {
  m <- merge(d[d$pers > 0 & d$va > 0, ], aggregate(cbind(pers, va) ~ grupo, data = d[d$pers > 0 & d$va > 0, ], FUN = sum), by = "grupo", suffixes = c("", "_g"))
  m$lr <- log((m$va / m$pers) / (m$va_g / m$pers_g))
  do.call(rbind, lapply(split(m, m$unidad), function(z) data.frame(censo = etiqueta, unidad = z$unidad[1], personal = round(sum(z$pers)),
          indice = round(exp(sum(z$pers * z$lr) / sum(z$pers)), 2))))
}
ind <- do.call(rbind, lapply(names(censos), function(a) indice(censos[[a]], a)))
tabla19 <- reshape(ind[, c("unidad", "censo", "indice")], idvar = "unidad", timevar = "censo", direction = "wide")
names(tabla19) <- sub("indice.", "indice_", names(tabla19), fixed = TRUE)
pe <- reshape(ind[, c("unidad", "censo", "personal")], idvar = "unidad", timevar = "censo", direction = "wide")
tabla19$pct_personal_1946 <- round(100 * pe$personal.1946 / sum(pe$personal.1946), 1)
tabla19$pct_personal_1963 <- round(100 * pe$personal.1963 / sum(pe$personal.1963), 1)
tabla19 <- tabla19[order(-tabla19$indice_1946), ]
cat("\n=== TABLA 19. Valor agregado por ocupado por jurisdiccion, a igual composicion (pais = 1) ===\n"); print(tabla19, row.names = FALSE)
cat("\nCorrelacion del indice entre censos (ponderada por personal de 1946): 1946-1953",
    round(cov.wt(tabla19[, c("indice_1946", "indice_1953")], wt = tabla19$pct_personal_1946 / 100, cor = TRUE)$cor[1, 2], 2), " 1946-1963",
    round(cov.wt(tabla19[, c("indice_1946", "indice_1963")], wt = tabla19$pct_personal_1946 / 100, cor = TRUE)$cor[1, 2], 2), "\n")

# --- Puente a 1973 y 1984: produccion por ocupado de TODA la industria, por jurisdiccion ---
# El censo de 1985 (cuadro 5) da, por jurisdiccion, el personal remunerado y el porcentaje del valor de produccion
# de 1973 y 1984. No hay cruce con ramas ni valor agregado: es valor de produccion, sin corregir por composicion,
# y el porcentaje viene con un decimal (ruido en las provincias chicas). Sirve para ver las jurisdicciones grandes.
p85 <- read.csv("datos/cne1985_cuadro5_jurisdicciones_1973_1984.csv")
p85$jurisdiccion[p85$jurisdiccion %in% austral] <- "Patagonia austral"
p85 <- aggregate(. ~ jurisdiccion, data = p85, FUN = sum)
rel <- function(pers, prod) round((prod / sum(prod)) / (pers / sum(pers)), 2)
dsv <- function(pers, prod) { l <- pers / sum(pers); r <- log(pmax(prod / sum(prod), 0.0005) / l); round(sqrt(sum(l * (r - sum(l * r))^2)), 3) }
d63b <- read.csv("datos/cne1963_jurisdiccion_agrupacion.csv", encoding = "UTF-8")
d63b$jurisdiccion <- chartr("\u00e1\u00e9\u00ed\u00f3\u00fa", "aeiou", d63b$jurisdiccion)
d63b <- d63b[d63b$agrupacion == "total" & !d63b$jurisdiccion %in% c("Total del pais", "Partidos del Gran Buenos Aires", "Demas partidos de Buenos Aires"), ]
d63b$jurisdiccion[d63b$jurisdiccion %in% austral] <- "Patagonia austral"
ajb <- d63b$establecimientos_1963 / d63b$establecimientos_1964; hb <- as.numeric(d63b$horas_obrero_centenares) * 100
d63b$eq <- (d63b$personal_1964 - d63b$obreros_1964) * ajb + hb / (sum(hb) / sum(d63b$obreros_1964 * ajb))
d63b <- aggregate(cbind(eq, productos_elaborados) ~ jurisdiccion, data = transform(d63b, productos_elaborados = as.numeric(productos_elaborados)), FUN = sum)
tabla20 <- merge(data.frame(unidad = d63b$jurisdiccion, produccion_por_ocupado_1963 = rel(d63b$eq, d63b$productos_elaborados), pct_personal_1963 = round(100 * d63b$eq / sum(d63b$eq), 1)),
                 data.frame(unidad = p85$jurisdiccion, produccion_por_ocupado_1973 = rel(p85$personal_remunerado_1973, p85$pct_valor_produccion_1973),
                            produccion_por_ocupado_1984 = rel(p85$personal_remunerado_1984, p85$pct_valor_produccion_1984),
                            pct_personal_1984 = round(100 * p85$personal_remunerado_1984 / sum(p85$personal_remunerado_1984), 1)), by = "unidad")
tabla20 <- tabla20[order(-tabla20$pct_personal_1963), c(1, 2, 4, 5, 3, 6)]
cat("\n=== TABLA 20. Valor de produccion por ocupado, toda la industria (pais = 1), 1963, 1973 y 1984 ===\n"); print(tabla20, row.names = FALSE)
cat("Desvio del log entre jurisdicciones, ponderado por personal: 1963", dsv(d63b$eq, d63b$productos_elaborados),
    " 1973", dsv(p85$personal_remunerado_1973, p85$pct_valor_produccion_1973), " 1984", dsv(p85$personal_remunerado_1984, p85$pct_valor_produccion_1984), "\n")
write.csv(tabla20, "resultados/tabla20_regiones_produccion_por_ocupado_1963_1984.csv", row.names = FALSE)

write.csv(tabla17, "resultados/tabla17_regiones_por_grupo.csv", row.names = FALSE)
write.csv(tabla18, "resultados/tabla18_regiones_resumen.csv", row.names = FALSE)
write.csv(tabla19, "resultados/tabla19_regiones_indice.csv", row.names = FALSE)

acentos <- c("Rio Negro" = "R\u00edo Negro", "Neuquen" = "Neuqu\u00e9n", "Tucuman" = "Tucum\u00e1n", "Cordoba" = "C\u00f3rdoba", "Entre Rios" = "Entre R\u00edos")
orden <- tabla19$unidad[order(tabla19$indice_1946)]
ind$etiqueta <- factor(ifelse(ind$unidad %in% names(acentos), acentos[ind$unidad], ind$unidad),
                       levels = ifelse(orden %in% names(acentos), acentos[orden], orden))
f10 <- ggplot(ind, aes(indice, etiqueta, colour = censo, shape = censo)) +
  geom_vline(xintercept = 1, colour = "grey60") +
  geom_point(size = 2.8) +
  scale_colour_manual(values = c("1946" = "#940028", "1953" = "#000000", "1963" = "#8C8C8C")) +
  scale_shape_manual(values = c("1946" = 16, "1953" = 17, "1963" = 15)) +
  labs(title = "Valor agregado por ocupado en la industria, por jurisdicci\u00f3n",
       subtitle = "A igual composici\u00f3n por grupos de industria; total del pa\u00eds de cada censo = 1",
       x = NULL, y = NULL,
       caption = "Fuente: elaboraci\u00f3n propia con datos de los censos industriales de 1946 y 1954 y del censo econ\u00f3mico de 1963.\n1963: productos elaborados menos materia prima y combustibles.") +
  theme_minimal(base_size = 12) +
  theme(panel.grid.minor = element_blank(), legend.position = "bottom", legend.title = element_blank(), plot.title = element_text(face = "bold"))
ggsave("resultados/fig10_regiones_1946_1963.png", f10, width = 8, height = 7, dpi = 300, bg = "white")
cat("\nListo. Tablas 17 a 20 y figura 10 guardadas en 'resultados'.\n")
