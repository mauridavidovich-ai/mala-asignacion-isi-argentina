# =============================================================================
# Proyecto final Macro III (MAE UCEMA) - Mauricio Davidovich
# Paso 3: brechas entre las 22 divisiones de la industria, corregidas por
#         intensidad de capital con las participaciones del salario de Estados
#         Unidos (como hacen Hsieh y Klenow, 2009)
# Datos: BIICA (datos/BIICA.xlsx, ver paso 2) y NBER-CES Manufacturing Industry
#        Database (Becker, Gray y Marvakov). La base del NBER no se puede
#        redistribuir: el script la descarga y NO hay que subirla a GitHub.
# =============================================================================

library(readxl)
library(ggplot2)
dir.create("datos", showWarnings = FALSE); dir.create("resultados", showWarnings = FALSE)

arch_biica <- "datos/BIICA.xlsx"
if (!file.exists(arch_biica)) stop("Falta el archivo datos/BIICA.xlsx (ver paso 2).")
url_nber  <- "https://data.nber.org/nberces/nberces5818v1/nberces5818v1_s1987.csv"
arch_nber <- "datos/nberces5818v1_s1987.csv"
if (!file.exists(arch_nber)) download.file(url_nber, arch_nber, mode = "wb")

censos <- c(1914, 1935, 1946, 1953, 1963, 1973, 1984, 1993, 2003)

# ---- 1. Estados Unidos: participacion del salario por division --------------
# Correspondencia entre la clasificacion de EE.UU. (SIC 1987) y las divisiones
# de la CIIU Rev. 3 que usa la BIICA. Es una aproximacion hecha a dos y tres digitos.
sic_a_ciiu <- function(sic) {
  a <- sic %/% 100; b <- sic %/% 10
  tabla <- c("20" = 15, "21" = 16, "22" = 17, "23" = 18, "31" = 19, "24" = 20, "26" = 21, "27" = 22,
             "29" = 23, "28" = 24, "30" = 25, "32" = 26, "33" = 27, "34" = 28, "38" = 33, "25" = 36, "39" = 36)
  out <- unname(tabla[as.character(a)])
  out[a == 35] <- ifelse(b[a == 35] == 357, 30, 29)                       # maquinaria; 357 = equipo de oficina
  out[a == 36] <- ifelse(b[a == 36] == 363, 29,                           # 363 = electrodomesticos
                         ifelse(b[a == 36] %in% c(365, 366, 367), 32, 31))  # radio y TV; resto = aparatos electricos
  out[a == 37] <- ifelse(b[a == 37] == 371, 34, 35)                       # automotores; resto del equipo de transporte
  out
}
n <- read.csv(arch_nber)
n <- n[n$year >= 1958 & n$year <= 1993, ]
n$division <- sic_a_ciiu(n$sic)
eeuu <- aggregate(cbind(pay, vadd) ~ division, data = n, FUN = sum)
# Salarios / valor agregado. Se multiplica por 1,5 porque la nomina no incluye
# aportes ni beneficios (mismo ajuste que Hsieh y Klenow).
eeuu$part_salario <- 1.5 * eeuu$pay / eeuu$vadd

# ---- 2. Argentina: empleo y valor agregado por division (BIICA) -------------
leer_divisiones <- function(hoja) {
  d <- as.data.frame(suppressMessages(read_excel(arch_biica, sheet = hoja, col_names = FALSE, col_types = "text")))
  d <- d[4:nrow(d), 1:13]
  names(d) <- c("division", "letra", "rama", "1895", censos)
  d <- d[!is.na(d$rama), ]
  tot <- which(trimws(d$rama) == "INDUSTRIA MANUFACTURERA")
  fin <- if (length(tot) > 2) tot[3] - 1 else nrow(d)
  d <- d[(tot[2] + 1):fin, ]                       # segundo bloque: resumen por division
  for (a in as.character(censos)) d[[a]] <- suppressWarnings(as.numeric(d[[a]]))
  d$division <- as.numeric(d$division)
  d
}
ocupados <- leer_divisiones("TABLA 2")
va       <- leer_divisiones("TABLA 3")
stopifnot(nrow(ocupados) == 22, all(ocupados$division == va$division), all(va$division %in% eeuu$division))
b <- eeuu$part_salario[match(va$division, eeuu$division)]     # participacion del salario (EE.UU.)

tabla6 <- data.frame(division = va$division, nombre = trimws(va$rama), part_salario_eeuu = round(b, 2))
cat("\n=== TABLA 6. Participacion del salario en el valor agregado, Estados Unidos 1958-1993 ===\n")
print(tabla6, row.names = FALSE)
write.csv(tabla6, "resultados/tabla6_participacion_salario_eeuu.csv", row.names = FALSE)

# ---- 3. Medidas -------------------------------------------------------------
# Con una funcion Cobb-Douglas, el producto marginal del trabajo de la rama i es
#   (participacion del salario)_i x (valor agregado / ocupados)_i
# Si el trabajo estuviera bien asignado, ese producto seria igual en todas las ramas.
# "bruto"    = dispersion del valor agregado por ocupado
# "ajustado" = dispersion del producto marginal del trabajo
# "ganancia" = cuanto subiria el producto industrial si el trabajo se reasignara
#              entre divisiones hasta igualar productos marginales, con el capital fijo
medidas <- function(filas, etiqueta) {
  out <- data.frame()
  for (a in as.character(censos)) {
    s <- va[[a]][filas]; l <- ocupados[[a]][filas]; bb <- b[filas]
    ok <- !is.na(s) & !is.na(l) & s > 0 & l > 0
    s <- s[ok] / sum(s[ok]); l <- l[ok] / sum(l[ok]); bb <- bb[ok]
    bruto <- log(s / l); ajustado <- bruto + log(bb)
    desvio <- function(x) sqrt(sum(l * (x - sum(l * x))^2))
    l_optimo <- s * bb / sum(s * bb)
    ganancia <- 100 * (exp(sum(s * bb * log(l_optimo / l))) - 1)
    out <- rbind(out, data.frame(muestra = etiqueta, censo = as.numeric(a), divisiones = sum(ok),
                                 desvio_bruto = desvio(bruto), desvio_ajustado = desvio(ajustado),
                                 ganancia_pct = ganancia))
  }
  out
}
todas  <- rep(TRUE, 22)
sin_pt <- !(va$division %in% c(16, 23))            # sin tabaco ni refinacion de petroleo
tabla7 <- rbind(medidas(todas, "Todas las divisiones"), medidas(sin_pt, "Sin petroleo ni tabaco"))
tabla7[, 4:5] <- round(tabla7[, 4:5], 3); tabla7$ganancia_pct <- round(tabla7$ganancia_pct, 1)
cat("\n=== TABLA 7. Brechas entre divisiones industriales, brutas y corregidas ===\n")
print(tabla7, row.names = FALSE)
write.csv(tabla7, "resultados/tabla7_brechas_ajustadas.csv", row.names = FALSE)

# ---- 4. Figura --------------------------------------------------------------
g <- tabla7[tabla7$muestra == "Sin petroleo ni tabaco" & tabla7$censo >= 1935 & tabla7$censo <= 1993, ]
largo <- rbind(data.frame(censo = g$censo, serie = "Valor agregado por ocupado", valor = g$desvio_bruto),
               data.frame(censo = g$censo, serie = "Corregido por intensidad de capital", valor = g$desvio_ajustado))
f5 <- ggplot(largo, aes(censo, valor, color = serie)) +
  geom_line(linewidth = 1.1) + geom_point(size = 2.5) +
  scale_color_manual(values = c("Valor agregado por ocupado" = "#A6A6A6", "Corregido por intensidad de capital" = "#940028")) +
  scale_x_continuous(breaks = c(1935, 1946, 1953, 1963, 1973, 1984, 1993)) +
  labs(title = "Brechas entre divisiones industriales, con y sin correcci\u00f3n",
       subtitle = "Desv\u00edo est\u00e1ndar del logaritmo, ponderado por empleo. 20 divisiones, sin petr\u00f3leo ni tabaco",
       x = NULL, y = NULL,
       caption = "Fuente: elaboraci\u00f3n propia con datos de la BIICA y de la NBER-CES Manufacturing Industry Database.") +
  theme_minimal(base_size = 13) +
  theme(panel.grid.minor = element_blank(), panel.grid.major.x = element_blank(),
        legend.position = "bottom", legend.title = element_blank(), plot.title = element_text(face = "bold"))
ggsave("resultados/fig5_brechas_ajustadas.png", f5, width = 8, height = 5, dpi = 300, bg = "white")

cat("\nListo. Tablas 6 y 7 y figura 5 guardadas en 'resultados'.\n")
