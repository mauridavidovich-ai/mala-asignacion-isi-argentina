# =============================================================================
# Proyecto final Macro III (MAE UCEMA) - Mauricio Davidovich
# Paso 11: eran demasiado chicas las plantas argentinas? Rama por rama
#   A. Ocupados por establecimiento en las 79 ramas de la BIICA (1973) contra
#      empleados por establecimiento en las mismas ramas de Estados Unidos (1972)
#   B. Lo mismo por division y sacando los talleres: establecimientos de 11 y mas
#      ocupados (10 y mas en Estados Unidos) y peso de los de mas de 100
#   C. Primera mirada: la diferencia de tamanio se asocia con la proteccion de 1969?
# Datos:
#   datos/BIICA.xlsx (Kulfas y Salles, 2018): establecimientos y ocupados por rama
#   datos/eeuu_SIZ72MOD.txt: Census of Manufactures de 1972 por industria a 4
#     digitos de la SIC y tamanio (Harvard Dataverse, doi:10.7910/DVN/QAWUV5)
#   datos/concordancia_biica_sic1972.csv: correspondencia PROPIA entre las ramas
#     de la BIICA y la SIC de 1972, con una columna de confianza (alta, media, baja)
#   datos/cne1974_division_tamanio.csv: censo de 1974, division por tamanio
#   datos/balassa1982_tabla5_9.csv y concordancia_biica_balassa.csv (paso 4)
# Avisos:
#   - El promedio simple de ocupados por establecimiento depende mucho de cuantos
#     talleres muy chicos cuenta cada censo. Argentina cuenta duenios y familiares;
#     Estados Unidos solo empleados. Por eso la parte B repite la comparacion solo
#     con establecimientos de 11 y mas ocupados.
#   - La correspondencia entre clasificaciones es aproximada. Los resultados se
#     muestran con todas las ramas y solo con las de confianza alta.
#   - Que una planta sea mas chica que la de Estados Unidos no prueba por si solo
#     que sea ineficiente: el mercado argentino era mucho menor. Lo que importa
#     es si la diferencia es mayor donde hubo mas proteccion (parte C).
# =============================================================================

library(readxl)
library(ggplot2)
dir.create("resultados", showWarnings = FALSE)
options(width = 220)
censos <- c(1914, 1935, 1946, 1953, 1963, 1973, 1984, 1993, 2003)

# ---- Argentina: BIICA --------------------------------------------------------
leer_tabla <- function(hoja) {
  d <- as.data.frame(suppressMessages(read_excel("datos/BIICA.xlsx", sheet = hoja, col_names = FALSE, col_types = "text")))
  d <- d[4:nrow(d), 1:13]
  names(d) <- c("division", "letra", "rama", "1895", censos)
  d <- d[!is.na(d$rama), ]
  tot <- which(trimws(d$rama) == "INDUSTRIA MANUFACTURERA")
  d <- d[(tot[1] + 1):(tot[2] - 1), ]
  for (i in seq_len(nrow(d))) if (is.na(d$division[i]) && i > 1) d$division[i] <- d$division[i - 1]
  d <- d[!is.na(d$letra), ]
  for (a in as.character(censos)) d[[a]] <- suppressWarnings(as.numeric(d[[a]]))
  d$clave <- paste0(as.integer(d$division), trimws(d$letra)); d$rama <- trimws(d$rama)
  d
}
estab <- leer_tabla("TABLA 1"); ocupados <- leer_tabla("TABLA 2")
stopifnot(nrow(estab) == 79, all(estab$clave == ocupados$clave))

# ---- Estados Unidos, 1972 -----------------------------------------------------
arch <- "datos/eeuu_SIZ72MOD.txt"
if (!file.exists(arch)) download.file("https://dataverse.harvard.edu/api/access/datafile/2722960", arch, mode = "wb")
ln <- readLines(arch, warn = FALSE); ln <- ln[nchar(trimws(ln)) > 0]
num <- function(desde, ancho) { v <- suppressWarnings(as.numeric(trimws(substr(ln, desde, desde + ancho - 1)))); v[is.na(v) | v < 0] <- 0; v }
u <- data.frame(sic = num(1, 4), cl = num(5, 2), est = num(8, 7), emp = 1000 * num(15, 7))    # empleados en miles en el archivo
u$sic <- ifelse(u$sic == 0, 1, ifelse(u$sic %% 100 == 0, u$sic / 100, u$sic))     # 0 = toda la industria; 2000 = grupo 20
u4 <- u[u$sic >= 2011, ]                                    # industrias a 4 digitos
u4 <- u4[!duplicated(u4[, c("sic", "cl")]), ]               # el archivo repite un codigo (3639)
# clases de empleo: 1 = 1 a 4; 2 = 5 a 9; 3 = 10 a 19; 4 = 20 a 49; 5 = 50 a 99; 6 a 10 = 100 y mas

# ---- Correspondencia: cada industria de la SIC va a una sola rama ------------
conc <- read.csv("datos/concordancia_biica_sic1972.csv", stringsAsFactors = FALSE, colClasses = "character")
stopifnot(all(estab$clave %in% conc$rama_biica))
pares <- do.call(rbind, lapply(seq_len(nrow(conc)), function(i) {
  tk <- strsplit(trimws(conc$sic_1972[i]), " +")[[1]]; tk <- tk[tk != ""]
  if (length(tk) == 0) return(NULL); data.frame(rama = conc$rama_biica[i], prefijo = tk, stringsAsFactors = FALSE) }))
codigos <- sort(unique(u4$sic))
asignar <- function(s) {                                    # gana el prefijo mas largo
  ok <- pares[startsWith(as.character(s), pares$prefijo), ]
  if (nrow(ok) == 0) return(NA)
  ok <- ok[nchar(ok$prefijo) == max(nchar(ok$prefijo)), ]
  if (length(unique(ok$rama)) > 1) stop("La industria ", s, " esta asignada a mas de una rama")
  ok$rama[1]
}
mapa <- data.frame(sic = codigos, rama = sapply(codigos, asignar), stringsAsFactors = FALSE)
cat("Industrias de Estados Unidos a 4 digitos:", nrow(mapa), "| asignadas a una rama:", sum(!is.na(mapa$rama)),
    "| empleo cubierto:", round(100 * sum(u4$emp[u4$cl == 0 & u4$sic %in% mapa$sic[!is.na(mapa$rama)]]) / sum(u4$emp[u4$cl == 0]), 1), "%\n")
cat("Sin asignar:", paste(mapa$sic[is.na(mapa$rama)], collapse = " "), "\n")
u4$rama <- mapa$rama[match(u4$sic, mapa$sic)]
us_tot <- aggregate(cbind(est, emp) ~ rama, data = u4[u4$cl == 0 & !is.na(u4$rama), ], FUN = sum)
us_10  <- aggregate(cbind(est, emp) ~ rama, data = u4[u4$cl >= 3 & u4$cl <= 10 & !is.na(u4$rama), ], FUN = sum)
us_100 <- aggregate(emp ~ rama, data = u4[u4$cl >= 6 & u4$cl <= 10 & !is.na(u4$rama), ], FUN = sum)

# ---- A. Tabla por rama ---------------------------------------------------------
t25 <- data.frame(rama = estab$clave, nombre = estab$rama, establecimientos_arg = estab[["1973"]], ocupados_arg = ocupados[["1973"]])
t25$tamanio_arg <- t25$ocupados_arg / t25$establecimientos_arg
i <- match(t25$rama, us_tot$rama)
t25$establecimientos_eeuu <- us_tot$est[i]; t25$empleados_eeuu <- us_tot$emp[i]
t25$tamanio_eeuu <- t25$empleados_eeuu / t25$establecimientos_eeuu
t25$tamanio_eeuu_10_y_mas <- us_10$emp[match(t25$rama, us_10$rama)] / us_10$est[match(t25$rama, us_10$rama)]
t25$empleo_eeuu_en_100_y_mas_pct <- 100 * us_100$emp[match(t25$rama, us_100$rama)] / t25$empleados_eeuu
t25$cociente <- t25$tamanio_eeuu / t25$tamanio_arg          # cuantas veces mas grande es la planta media de Estados Unidos
t25$confianza <- conc$confianza[match(t25$rama, conc$rama_biica)]
t25 <- t25[is.finite(t25$cociente) & t25$ocupados_arg > 0, ]
t25 <- t25[order(-t25$cociente), ]
red <- function(d) { n <- sapply(d, is.numeric); d[n] <- lapply(d[n], function(v) ifelse(abs(v) >= 100, round(v), round(v, 1))); d }
cat("\n=== TABLA 25. Ocupados por establecimiento, Argentina 1973 y Estados Unidos 1972, por rama ===\n")
cat("(cociente = tamanio medio en Estados Unidos / tamanio medio en Argentina; ordenado de mayor a menor)\n")
print(red(t25[, c("rama", "nombre", "establecimientos_arg", "ocupados_arg", "tamanio_arg", "tamanio_eeuu", "cociente", "empleo_eeuu_en_100_y_mas_pct", "confianza")]), row.names = FALSE)

resumir <- function(d, etiqueta) {
  w <- d$ocupados_arg / sum(d$ocupados_arg)
  data.frame(muestra = etiqueta, ramas = nrow(d),
    tamanio_arg = round(sum(d$ocupados_arg) / sum(d$establecimientos_arg), 1),
    tamanio_eeuu = round(sum(d$empleados_eeuu) / sum(d$establecimientos_eeuu), 1),
    cociente_mediana = round(median(d$cociente), 1),
    cociente_medio_ponderado = round(exp(sum(w * log(d$cociente))), 1),       # media geometrica, pesos = empleo argentino
    ramas_con_planta_mas_chica = sum(d$cociente > 1),
    ramas_cociente_mayor_a_5 = sum(d$cociente > 5),
    # cuantos establecimientos habria con el empleo argentino y el tamanio de planta de Estados Unidos en cada rama
    establecimientos_arg = sum(d$establecimientos_arg),
    establecimientos_con_tamanio_eeuu = round(sum(d$ocupados_arg / d$tamanio_eeuu)))
}
t26 <- rbind(resumir(t25, "Todas las ramas"), resumir(t25[t25$confianza %in% c("alta", "media"), ], "Confianza alta y media"),
             resumir(t25[t25$confianza == "alta", ], "Confianza alta"))
cat("\n=== TABLA 26. Resumen ===\n"); print(t26, row.names = FALSE)

# ---- B. Por division, con los tamanios: sin talleres --------------------------
a <- read.csv("datos/cne1974_division_tamanio.csv")
rev2 <- c("20" = 31, "21" = 31, "22" = 32, "23" = 32, "31" = 32, "24" = 33, "25" = 33, "26" = 34, "27" = 34, "28" = 35,
          "29" = 35, "30" = 35, "32" = 36, "33" = 37, "34" = 38, "35" = 38, "36" = 38, "37" = 38, "38" = 38, "39" = 39)
nom_div <- c("31" = "Alimentos, bebidas y tabaco", "32" = "Textiles, confecciones y cuero", "33" = "Madera y muebles",
             "34" = "Papel e imprenta", "35" = "Quimicos, petroleo, caucho y plastico", "36" = "Minerales no metalicos",
             "37" = "Metales basicos", "38" = "Productos metalicos, maquinaria y equipo", "39" = "Otras")
u2 <- u[u$sic >= 20 & u$sic <= 39, ]; u2$g <- unname(rev2[as.character(u2$sic)])
t27 <- data.frame()
for (g in sort(unique(a$division))) {
  x <- a[a$division == g, ]; z <- u2[u2$g == g, ]
  t27 <- rbind(t27, data.frame(division = g, nombre = nom_div[as.character(g)],
    tamanio_arg = sum(x$personal_total) / sum(x$establecimientos),
    tamanio_eeuu = sum(z$emp[z$cl == 0]) / sum(z$est[z$cl == 0]),
    tamanio_arg_11_y_mas = sum(x$personal_total[x$clase >= 3]) / sum(x$establecimientos[x$clase >= 3]),
    tamanio_eeuu_10_y_mas = sum(z$emp[z$cl >= 3 & z$cl <= 10]) / sum(z$est[z$cl >= 3 & z$cl <= 10]),
    empleo_arg_en_mas_de_100_pct = 100 * sum(x$personal_total[x$clase == 5]) / sum(x$personal_total),
    empleo_eeuu_en_100_y_mas_pct = 100 * sum(z$emp[z$cl >= 6 & z$cl <= 10]) / sum(z$emp[z$cl >= 1 & z$cl <= 10]),
    tamanio_arg_mas_de_100 = sum(x$personal_total[x$clase == 5]) / sum(x$establecimientos[x$clase == 5]),
    tamanio_eeuu_100_y_mas = sum(z$emp[z$cl >= 6 & z$cl <= 10]) / sum(z$est[z$cl >= 6 & z$cl <= 10])))
}
x <- a; z <- u[u$sic == 1, ]
t27 <- rbind(t27, data.frame(division = 3, nombre = "Toda la industria",
    tamanio_arg = sum(x$personal_total) / sum(x$establecimientos), tamanio_eeuu = sum(z$emp[z$cl == 0]) / sum(z$est[z$cl == 0]),
    tamanio_arg_11_y_mas = sum(x$personal_total[x$clase >= 3]) / sum(x$establecimientos[x$clase >= 3]),
    tamanio_eeuu_10_y_mas = sum(z$emp[z$cl >= 3 & z$cl <= 10]) / sum(z$est[z$cl >= 3 & z$cl <= 10]),
    empleo_arg_en_mas_de_100_pct = 100 * sum(x$personal_total[x$clase == 5]) / sum(x$personal_total),
    empleo_eeuu_en_100_y_mas_pct = 100 * sum(z$emp[z$cl >= 6 & z$cl <= 10]) / sum(z$emp[z$cl >= 1 & z$cl <= 10]),
    tamanio_arg_mas_de_100 = sum(x$personal_total[x$clase == 5]) / sum(x$establecimientos[x$clase == 5]),
    tamanio_eeuu_100_y_mas = sum(z$emp[z$cl >= 6 & z$cl <= 10]) / sum(z$est[z$cl >= 6 & z$cl <= 10])))
cat("\n=== TABLA 27. Por division: tamanio medio con y sin talleres, y peso de los establecimientos grandes ===\n")
print(red(t27), row.names = FALSE)

# ---- C. Primera mirada: diferencia de tamanio y proteccion de 1969 ------------
t59 <- read.csv("datos/balassa1982_tabla5_9.csv"); cb <- read.csv("datos/concordancia_biica_balassa.csv", stringsAsFactors = FALSE)
t25$proteccion <- sapply(t25$rama, function(k) {
  s <- as.numeric(strsplit(cb$sectores_balassa[cb$rama_biica == k], " ")[[1]])
  mean(t59$tipo_cambio_mercancia_mercado_interno[match(s, t59$sector_ciiu_rev1)]) - 1 })
robusto <- function(m) { X <- model.matrix(m); e <- residuals(m); n <- nrow(X); k <- ncol(X); pan <- solve(t(X) %*% X)
  sqrt(diag(pan %*% (t(X) %*% (X * e^2)) %*% pan) * n / (n - k)) }
reg <- function(d, etiqueta) {
  d <- d[is.finite(d$proteccion) & !grepl("REFINACI|TABACO", d$nombre), ]
  m1 <- lm(log(cociente) ~ proteccion, data = d); m2 <- lm(log(cociente) ~ proteccion + log(tamanio_eeuu), data = d)
  data.frame(muestra = etiqueta, ramas = nrow(d), coef_proteccion = round(coef(m1)[2], 2), ee = round(robusto(m1)[2], 2), R2 = round(summary(m1)$r.squared, 2),
             correlacion_de_rangos = round(cor(d$cociente, d$proteccion, method = "spearman"), 2),
             coef_con_tamanio_eeuu = round(coef(m2)[2], 2), ee2 = round(robusto(m2)[2], 2), coef_tamanio_eeuu = round(coef(m2)[3], 2), ee3 = round(robusto(m2)[3], 2))
}
t28 <- rbind(reg(t25, "Todas las ramas"), reg(t25[t25$confianza %in% c("alta", "media"), ], "Confianza alta y media"), reg(t25[t25$confianza == "alta", ], "Confianza alta"))
rownames(t28) <- NULL
cat("\n=== TABLA 28. Log del cociente de tamanios (EE.UU. / Argentina) y proteccion nominal de 1969 ===\n")
cat("(coeficiente positivo = la planta argentina es mas chica, frente a la de Estados Unidos, donde hubo mas proteccion; sin petroleo ni tabaco)\n")
print(t28, row.names = FALSE)

write.csv(red(t25), "resultados/tabla25_tamanio_de_planta_por_rama.csv", row.names = FALSE)
write.csv(t26, "resultados/tabla26_tamanio_de_planta_resumen.csv", row.names = FALSE)
write.csv(red(t27), "resultados/tabla27_tamanio_de_planta_por_division.csv", row.names = FALSE)
write.csv(t28, "resultados/tabla28_tamanio_de_planta_y_proteccion.csv", row.names = FALSE)

# ---- Figura 13 -------------------------------------------------------------------
corto <- c("34A" = "Automotores", "15H" = "Az\u00facar", "15G" = "Panader\u00eda", "27A" = "Metales comunes",
           "18A" = "Ropa", "24B" = "Medicamentos", "15A" = "Carnes", "36A" = "Muebles de madera",
           "35C" = "Aeronaves", "15N" = "Cerveza", "16A" = "Tabaco", "29C" = "Maq. agropecuaria", "25A" = "Cubiertas", "19A" = "Calzado")
t25$etiqueta <- ifelse(t25$rama %in% names(corto), corto[t25$rama], "")
g13 <- ggplot(t25, aes(tamanio_eeuu, tamanio_arg)) +
  geom_abline(slope = 1, intercept = 0, colour = "grey60", linetype = "dashed") +
  geom_point(aes(size = ocupados_arg), colour = "#940028", alpha = 0.6) +
  geom_text(aes(label = etiqueta), size = 3, vjust = -1, colour = "black") +
  scale_x_log10(breaks = c(5, 10, 20, 50, 100, 200, 500, 1000, 2000)) + scale_y_log10(breaks = c(2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000)) +
  scale_size_area(max_size = 9, guide = "none") + coord_cartesian(clip = "off") +
  labs(title = "Tama\u00f1o medio de planta por rama: Argentina y Estados Unidos",
       subtitle = "Ocupados por establecimiento, escala logar\u00edtmica.\nDebajo de la l\u00ednea punteada, la planta argentina es m\u00e1s chica",
       x = "Estados Unidos, 1972", y = "Argentina, 1973",
       caption = "Fuente: elaboraci\u00f3n propia con datos de la BIICA (Kulfas y Salles, 2018) y del Census of Manufactures de 1972.\nEl tama\u00f1o del c\u00edrculo es el empleo de la rama en Argentina. Correspondencia propia entre clasificaciones.") +
  theme_minimal(base_size = 13) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"), plot.caption = element_text(hjust = 0))
ggsave("resultados/fig13_tamanio_de_planta_por_rama.png", g13, width = 8.5, height = 6.2, dpi = 300, bg = "white")
cat("\nListo. Tablas 25 a 28 y figura 13 guardadas en 'resultados'.\n")
