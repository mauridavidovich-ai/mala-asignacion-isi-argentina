# =============================================================================
# Proyecto final Macro III (MAE UCEMA) - Mauricio Davidovich
# Paso 12: los talleres crecieron? Entraron o salieron establecimientos?
#   A. Peso de los establecimientos chicos y de los grandes en el empleo
#      industrial, 1935-1993, y la referencia de Estados Unidos
#   B. Como crecio el empleo industrial entre censos: por mas establecimientos
#      o por establecimientos mas grandes
#   C. Lo mismo rama por rama (79 ramas de la BIICA), y su relacion con la
#      proteccion de 1969 y con la diferencia de tamanio frente a Estados Unidos
#   D. Quien salio despues de 1973: establecimientos y personal por tamanio y
#      por division, 1963, 1973 y 1984
# Datos (todos ya usados en pasos anteriores):
#   datos/censos1935_1946_obreros_por_escala.csv, cne1963_escala_ocupacion.csv,
#   cne1963_cuadro1_total_pais.csv, cne1974_division_tamanio.csv,
#   cne1985_cuadro6_division_tamanio.csv, cne1994_cuadro3_division_tamanio.csv,
#   BIICA.xlsx, eeuu_SIZ63MOD.txt y eeuu_SIZ72MOD.txt, balassa1982_tabla5_9.csv,
#   concordancia_biica_balassa.csv y resultados/tabla25 (la genera el paso 11)
# Avisos:
#   - 1935 y 1946 clasifican por OBREROS y cuentan obreros; desde 1963 se
#     clasifica por personal ocupado, que incluye duenios, familiares y empleados.
#     Por eso el peso de los talleres de 1935 y 1946 esta subestimado frente al
#     de los censos posteriores. La serie sirve para ver si hay o no una caida.
#   - 1993: 15 de las 22 divisiones y el corte de arriba es 150 ocupados, no 100.
#   - Con dos censos solo se ve el cambio NETO en la cantidad de establecimientos
#     (entradas menos salidas), no cuantos entraron y cuantos salieron.
#   - La cobertura de los establecimientos muy chicos puede cambiar de un censo
#     a otro (el salto de 1946-1953 puede deberse en parte a eso), y algunas
#     ramas tienen saltos de clasificacion. Por eso se muestran medianas.
#   - En la parte C, la relacion entre el cambio de tamanio y la diferencia
#     inicial frente a Estados Unidos tiene un sesgo mecanico: las ramas con
#     tamanio medido bajo en 1973 tienden a subir despues por simple error de
#     medicion. Se informa, pero no se interpreta.
# =============================================================================

library(readxl)
library(ggplot2)
dir.create("resultados", showWarnings = FALSE)
options(width = 220)

# ---- A. Peso de chicos y grandes ----------------------------------------------
o <- read.csv("datos/censos1935_1946_obreros_por_escala.csv", stringsAsFactors = FALSE)
chicos  <- c("Hasta 5", "6 a 10", "Hasta 10")
grandes <- c("101 a 150", "151 a 200", "201 a 250", "251 a 500", "501 a 750", "751 a 1000", "Mas de 1000", "101 a 200", "201 a 300", "301 a 500", "501 a 1000")
fila_o <- function(anio) { x <- o[o$censo == anio, ]; con <- x[x$obreros > 0, ]
  data.frame(pais = "Argentina", anio = anio, unidad = "obreros",
    empleo_en_hasta_10_pct = 100 * sum(x$obreros[x$obreros_por_establecimiento %in% chicos]) / sum(x$obreros),
    empleo_en_mas_de_100_pct = 100 * sum(x$obreros[x$obreros_por_establecimiento %in% grandes]) / sum(x$obreros),
    establecimientos_de_hasta_10_pct = 100 * sum(con$establecimientos[con$obreros_por_establecimiento %in% chicos]) / sum(con$establecimientos)) }
fila_p <- function(pais, anio, unidad, cl, est, pers) data.frame(pais = pais, anio = anio, unidad = unidad,
    empleo_en_hasta_10_pct = 100 * sum(pers[cl <= 2]) / sum(pers), empleo_en_mas_de_100_pct = 100 * sum(pers[cl == 5]) / sum(pers),
    establecimientos_de_hasta_10_pct = 100 * sum(est[cl <= 2]) / sum(est))
a63 <- read.csv("datos/cne1963_escala_ocupacion.csv"); a63 <- a63[!is.na(a63$clase), ]
ab <- read.csv("datos/cne1963_cuadro1_total_pais.csv"); ab <- ab[ab$tamanio == "A y B", ]
b <- read.csv("datos/cne1974_division_tamanio.csv")
e <- read.csv("datos/cne1985_cuadro6_division_tamanio.csv"); e <- e[e$escala > 0, ]
c3 <- read.csv("datos/cne1994_cuadro3_division_tamanio.csv")
c3 <- c3[c3$orden_tamanio >= 0 & c3$verificado == 1 & c3$division %in% c(15, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 32, 34, 36), ]
s <- c3$orden_tamanio; cl93 <- ifelse(s <= 2, 1, ifelse(s == 3, 2, ifelse(s <= 6, 3, ifelse(s == 7, 4, 5))))
leer_eeuu <- function(anio) {
  ln <- readLines(paste0("datos/eeuu_SIZ", anio, "MOD.txt"), warn = FALSE); ln <- ln[nchar(trimws(ln)) > 0]
  num <- function(desde, ancho) { v <- suppressWarnings(as.numeric(trimws(substr(ln, desde, desde + ancho - 1)))); v[is.na(v) | v < 0] <- 0; v }
  d <- if (anio == "63") data.frame(sic = num(1, 4), cl = num(5, 4), est = num(11, 10), emp = num(21, 10)) else
                         data.frame(sic = num(1, 4), cl = num(5, 2), est = num(8, 7), emp = num(15, 7))
  d <- d[d$sic == (if (anio == "63") 1 else 0) & d$cl >= 1 & d$cl <= 10, ]
  d$c5 <- c(1, 2, 3, 3, 4, 5, 5, 5, 5, 5)[d$cl]; d }
u63 <- leer_eeuu("63"); u72 <- leer_eeuu("72")
t29 <- rbind(fila_o(1935), fila_o(1946),
  fila_p("Argentina", 1963, "personal, clase C", a63$clase, a63$establecimientos_cuadro5, a63$personal_total),
  fila_p("Argentina", 1963, "personal, con clases A y B", c(a63$clase, 1), c(a63$establecimientos_cuadro5, ab$establecimientos), c(a63$personal_total, ab$personal_ocupado)),
  fila_p("Argentina", 1973, "personal", b$clase, b$establecimientos, b$personal_total),
  fila_p("Argentina", 1984, "personal", e$escala, e$establecimientos, e$personal_total),
  fila_p("Argentina", 1993, "puestos; corte en 150", cl93, c3$locales, c3$puestos_total),
  fila_p("Estados Unidos", 1963, "empleados; cortes en 9 y 99", u63$c5, u63$est, u63$emp),
  fila_p("Estados Unidos", 1972, "empleados; cortes en 9 y 99", u72$c5, u72$est, u72$emp))
t29[, 4:6] <- round(t29[, 4:6], 1)
cat("\n=== TABLA 29. Peso de los establecimientos chicos y grandes ===\n"); print(t29, row.names = FALSE)

# ---- B. Empleo, establecimientos y tamanio medio entre censos (BIICA) ---------
censos <- c(1914, 1935, 1946, 1953, 1963, 1973, 1984, 1993, 2003)
leer_tabla <- function(hoja, total = FALSE) {
  d <- as.data.frame(suppressMessages(read_excel("datos/BIICA.xlsx", sheet = hoja, col_names = FALSE, col_types = "text")))
  d <- d[4:nrow(d), 1:13]; names(d) <- c("division", "letra", "rama", "1895", censos); d <- d[!is.na(d$rama), ]
  tot <- which(trimws(d$rama) == "INDUSTRIA MANUFACTURERA")
  for (a in c("1895", as.character(censos))) d[[a]] <- suppressWarnings(as.numeric(d[[a]]))
  if (total) return(d[tot[1], ])
  d <- d[(tot[1] + 1):(tot[2] - 1), ]
  for (i in seq_len(nrow(d))) if (is.na(d$division[i]) && i > 1) d$division[i] <- d$division[i - 1]
  d <- d[!is.na(d$letra), ]; d$clave <- paste0(as.integer(d$division), trimws(d$letra)); d$rama <- trimws(d$rama); d
}
estab <- leer_tabla("TABLA 1"); ocup <- leer_tabla("TABLA 2"); Te <- leer_tabla("TABLA 1", TRUE); To <- leer_tabla("TABLA 2", TRUE)
anios <- c("1895", as.character(censos))
niv <- data.frame(censo = as.numeric(anios), establecimientos = as.numeric(Te[anios]), ocupados = as.numeric(To[anios]))
niv$ocupados_por_establecimiento <- round(niv$ocupados / niv$establecimientos, 1)
cat("\n=== TABLA 30. Industria manufacturera: establecimientos, ocupados y tamanio medio (BIICA) ===\n"); print(niv, row.names = FALSE)

per <- list(c("1935", "1946"), c("1946", "1953"), c("1953", "1963"), c("1963", "1973"), c("1973", "1984"), c("1984", "1993"), c("1935", "1973"), c("1973", "1993"))
pct <- function(x) round(100 * (exp(x) - 1), 1)
t31 <- do.call(rbind, lapply(per, function(p) {
  dN <- log(Te[[p[2]]] / Te[[p[1]]]); dL <- log(To[[p[2]]] / To[[p[1]]])
  dn <- log(estab[[p[2]]] / estab[[p[1]]]); dl <- log(ocup[[p[2]]] / ocup[[p[1]]]); ok <- is.finite(dn) & is.finite(dl)
  data.frame(periodo = paste(p, collapse = "-"), ocupados_var_pct = pct(dL), establecimientos_var_pct = pct(dN), tamanio_medio_var_pct = pct(dL - dN),
    parte_del_cambio_por_establecimientos_pct = round(100 * dN / dL),
    ramas = sum(ok), ramas_con_menos_establecimientos = sum(dn[ok] < 0), ramas_con_menos_ocupados = sum(dl[ok] < 0),
    mediana_establecimientos_var_pct = pct(median(dn[ok])), mediana_tamanio_var_pct = pct(median((dl - dn)[ok])))
}))
cat("\n=== TABLA 31. Cambio entre censos: total de la industria y por rama ===\n")
cat("(parte del cambio por establecimientos: cuanto del cambio del empleo corresponde a la cantidad de establecimientos y no a su tamanio)\n")
print(t31, row.names = FALSE)

# ---- C. Relacion con la proteccion y con la diferencia de tamanio frente a EE.UU.
t59 <- read.csv("datos/balassa1982_tabla5_9.csv"); cb <- read.csv("datos/concordancia_biica_balassa.csv", stringsAsFactors = FALSE)
prot <- sapply(estab$clave, function(k) { v <- as.numeric(strsplit(cb$sectores_balassa[cb$rama_biica == k], " ")[[1]])
  mean(t59$tipo_cambio_mercancia_mercado_interno[match(v, t59$sector_ciiu_rev1)]) - 1 })
if (!file.exists("resultados/tabla25_tamanio_de_planta_por_rama.csv")) stop("Primero hay que correr el paso 11 (genera resultados/tabla25).")
t25 <- read.csv("resultados/tabla25_tamanio_de_planta_por_rama.csv", stringsAsFactors = FALSE)
coc <- log(t25$cociente[match(estab$clave, t25$rama)])
excluir <- grepl("REFINACI|TABACO", estab$rama)
robusto <- function(m) { X <- model.matrix(m); r <- residuals(m); n <- nrow(X); k <- ncol(X); pan <- solve(t(X) %*% X)
  sqrt(diag(pan %*% (t(X) %*% (X * r^2)) %*% pan) * n / (n - k)) }
una <- function(y, x, etiqueta_y, etiqueta_x, periodo) { d <- data.frame(y = y, x = x)[!excluir & is.finite(y) & is.finite(x), ]; m <- lm(y ~ x, data = d)
  data.frame(periodo = periodo, variable = etiqueta_y, explicada_por = etiqueta_x, ramas = nrow(d), coeficiente = round(coef(m)[2], 2), ee = round(robusto(m)[2], 2),
             correlacion_de_rangos = round(cor(d$y, d$x, method = "spearman"), 2)) }
t32 <- data.frame()
for (p in list(c("1963", "1973"), c("1973", "1984"), c("1984", "1993"), c("1973", "1993"))) {
  dn <- log(estab[[p[2]]] / estab[[p[1]]]); dl <- log(ocup[[p[2]]] / ocup[[p[1]]]); pp <- paste(p, collapse = "-")
  t32 <- rbind(t32, una(dn, prot, "cambio en establecimientos (log)", "proteccion de 1969", pp), una(dl, prot, "cambio en ocupados (log)", "proteccion de 1969", pp),
               una(dl - dn, prot, "cambio en tamanio medio (log)", "proteccion de 1969", pp))
  if (p[1] == "1973") t32 <- rbind(t32, una(dn, coc, "cambio en establecimientos (log)", "log del cociente de tamanios EE.UU./Argentina en 1973", pp),
               una(dl - dn, coc, "cambio en tamanio medio (log)", "log del cociente de tamanios EE.UU./Argentina en 1973", pp))
}
rownames(t32) <- NULL
cat("\n=== TABLA 32. Cambio por rama, proteccion de 1969 y diferencia de tamanio frente a Estados Unidos ===\n")
cat("(sin petroleo ni tabaco; ee = error estandar robusto)\n"); print(t32, row.names = FALSE)

write.csv(t29, "resultados/tabla29_peso_de_chicos_y_grandes.csv", row.names = FALSE)
write.csv(niv, "resultados/tabla30_establecimientos_y_ocupados.csv", row.names = FALSE)
write.csv(t31, "resultados/tabla31_cambio_entre_censos.csv", row.names = FALSE)
write.csv(t32, "resultados/tabla32_cambio_por_rama_y_proteccion.csv", row.names = FALSE)

# ---- Figura 14 -------------------------------------------------------------------
f <- niv[niv$censo >= 1935 & niv$censo <= 1993, ]; b35 <- f[f$censo == 1935, ]
f14 <- rbind(data.frame(censo = f$censo, serie = "ocu", y = 100 * f$ocupados / b35$ocupados),
             data.frame(censo = f$censo, serie = "est", y = 100 * f$establecimientos / b35$establecimientos),
             data.frame(censo = f$censo, serie = "tam", y = 100 * f$ocupados_por_establecimiento / b35$ocupados_por_establecimiento))
etiq <- c(ocu = "Ocupados", est = "Establecimientos", tam = "Ocupados por establecimiento")
g14 <- ggplot(f14, aes(censo, y, colour = serie, linetype = serie)) + geom_hline(yintercept = 100, colour = "grey70") +
  geom_line(linewidth = 1) + geom_point(size = 2.4) +
  scale_colour_manual(values = c(ocu = "#000000", est = "#7F7F7F", tam = "#940028"), labels = etiq, breaks = names(etiq)) +
  scale_linetype_manual(values = c(ocu = "solid", est = "dashed", tam = "solid"), labels = etiq, breaks = names(etiq)) +
  scale_x_continuous(breaks = f$censo) +
  labs(title = "La industria creci\u00f3 sumando establecimientos, no agrand\u00e1ndolos",
       subtitle = "Industria manufacturera argentina, censos de 1935 a 1993; 1935 = 100", x = NULL, y = NULL,
       caption = "Fuente: elaboraci\u00f3n propia con datos de la BIICA (Kulfas y Salles, 2018).\nParte del salto de 1946-1953 puede deberse a diferencias de cobertura entre censos.") +
  theme_minimal(base_size = 13) +
  theme(panel.grid.minor = element_blank(), legend.position = "bottom", legend.title = element_blank(),
        plot.title = element_text(face = "bold"), plot.caption = element_text(hjust = 0))
ggsave("resultados/fig14_establecimientos_y_tamanio_1935_1993.png", g14, width = 8.5, height = 5.4, dpi = 300, bg = "white")
# ---- D. Quien salio despues de 1973: por tamanio y por division ---------------
# Censos de 1974 y 1985: establecimientos y personal por division (CIIU Rev. 2) y tamanio.
# 1963: solo total de la industria (clase C, mas las clases A y B sumadas a "hasta 5").
nombres <- c("Hasta 5", "6 a 10", "11 a 50", "51 a 100", "Mas de 100")
ag <- function(cl, est, pers) { x <- aggregate(cbind(est, pers) ~ cl, data = data.frame(cl = cl, est = est, pers = pers), FUN = sum); x[order(x$cl), ] }
x63 <- ag(c(a63$clase, 1), c(a63$establecimientos_cuadro5, ab$establecimientos), c(a63$personal_total, ab$personal_ocupado))
x73 <- ag(b$clase, b$establecimientos, b$personal_total); x84 <- ag(e$escala, e$establecimientos, e$personal_total)
t33 <- data.frame(clase = nombres,
  establecimientos_1963 = x63$est, establecimientos_1973 = x73$est, establecimientos_1984 = x84$est,
  establecimientos_var_1963_1973_pct = round(100 * (x73$est / x63$est - 1)), establecimientos_var_1973_1984_pct = round(100 * (x84$est / x73$est - 1)),
  personal_1963 = round(x63$pers), personal_1973 = x73$pers, personal_1984 = x84$pers,
  personal_var_1963_1973_pct = round(100 * (x73$pers / x63$pers - 1)), personal_var_1973_1984_pct = round(100 * (x84$pers / x73$pers - 1)),
  tamanio_medio_1973 = round(x73$pers / x73$est, 1), tamanio_medio_1984 = round(x84$pers / x84$est, 1))
t33 <- rbind(t33, data.frame(clase = "Total", establecimientos_1963 = sum(x63$est), establecimientos_1973 = sum(x73$est), establecimientos_1984 = sum(x84$est),
  establecimientos_var_1963_1973_pct = round(100 * (sum(x73$est) / sum(x63$est) - 1)), establecimientos_var_1973_1984_pct = round(100 * (sum(x84$est) / sum(x73$est) - 1)),
  personal_1963 = round(sum(x63$pers)), personal_1973 = sum(x73$pers), personal_1984 = sum(x84$pers),
  personal_var_1963_1973_pct = round(100 * (sum(x73$pers) / sum(x63$pers) - 1)), personal_var_1973_1984_pct = round(100 * (sum(x84$pers) / sum(x73$pers) - 1)),
  tamanio_medio_1973 = round(sum(x73$pers) / sum(x73$est), 1), tamanio_medio_1984 = round(sum(x84$pers) / sum(x84$est), 1)))
cat("\n=== TABLA 33. Establecimientos y personal por tamanio, 1963, 1973 y 1984 ===\n")
cat("(1963: clase C mas clases A y B; el corte de 1963 a 1973 puede tener diferencias de cobertura en los mas chicos)\n"); print(t33, row.names = FALSE)

nom_div <- c("31" = "Alimentos, bebidas y tabaco", "32" = "Textiles, confecciones y cuero", "33" = "Madera y muebles", "34" = "Papel e imprenta",
             "35" = "Quimicos, petroleo, caucho y plastico", "36" = "Minerales no metalicos", "37" = "Metales basicos",
             "38" = "Productos metalicos, maquinaria y equipo", "39" = "Otras")
t34 <- do.call(rbind, lapply(sort(unique(b$division)), function(g) {
  p <- b[b$division == g, ]; q <- e[e$division == g, ]
  v <- function(k, col73, col84) round(100 * (sum(q[[col84]][q$escala %in% k]) / sum(p[[col73]][p$clase %in% k]) - 1))
  data.frame(division = g, nombre = nom_div[as.character(g)],
    establecimientos_hasta_10_var_pct = v(1:2, "establecimientos", "establecimientos"), establecimientos_11_a_100_var_pct = v(3:4, "establecimientos", "establecimientos"),
    establecimientos_mas_de_100_var_pct = v(5, "establecimientos", "establecimientos"),
    personal_hasta_10_var_pct = v(1:2, "personal_total", "personal_total"), personal_11_a_100_var_pct = v(3:4, "personal_total", "personal_total"),
    personal_mas_de_100_var_pct = v(5, "personal_total", "personal_total"),
    tamanio_grandes_1973 = round(sum(p$personal_total[p$clase == 5]) / sum(p$establecimientos[p$clase == 5])),
    tamanio_grandes_1984 = round(sum(q$personal_total[q$escala == 5]) / sum(q$establecimientos[q$escala == 5])))
}))
cat("\n=== TABLA 34. Cambio 1973-1984 por division y tamanio ===\n"); print(t34, row.names = FALSE)
# cuanto de la caida del personal entre 1973 y 1984 corresponde a cada clase
cat("\nAporte de cada clase al cambio del personal 1973-1984 (personas):\n")
print(data.frame(clase = nombres, cambio = x84$pers - x73$pers), row.names = FALSE)
write.csv(t33, "resultados/tabla33_establecimientos_por_tamanio_1963_1984.csv", row.names = FALSE)
write.csv(t34, "resultados/tabla34_cambio_1973_1984_por_division_y_tamanio.csv", row.names = FALSE)
cat("\nListo. Tablas 29 a 34 y figura 14 guardadas en 'resultados'.\n")
