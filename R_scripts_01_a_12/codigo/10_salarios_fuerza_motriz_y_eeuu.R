# =============================================================================
# Proyecto final Macro III (MAE UCEMA) - Mauricio Davidovich
# Paso 10: que hay detras de la brecha por tamanio
#   A. Estados Unidos como referencia: valor agregado y salarios por tamanio
#      del establecimiento en 1963, 1967 y 1972
#   B. Argentina: remuneraciones por tamanio (1973, 1984, 1993), fuerza motriz
#      (1984) y asalariados (1993). La medida se calcula con el trabajo medido
#      por ocupados (como en los pasos 7 y 8) y por masa salarial (como Hsieh y
#      Klenow, 2009)
#   C. Comparacion entre establecimientos de 11 y mas ocupados, y contrafacticos
#   D. Dos pruebas sobre 1973-1984: si se estiro el mismo orden o cambio, y si
#      el aumento esta en los salarios o en el resto del valor agregado
# Datos:
#   Estados Unidos: "Census Establishment Size Distribution Data, 1963, 1967,
#     1972" (Harvard Dataverse, doi:10.7910/DVN/QAWUV5, licencia CC0). Archivos
#     SIZ63MOD, SIZ67MOD y SIZ72MOD: toda la industria e industrias a 2 y 4
#     digitos de la SIC, por 10 clases de empleo. Se bajan solos si no estan.
#   Argentina: los tres archivos del paso 7 y el de 1963 del paso 8.
# Avisos:
#   - "Employees" de Estados Unidos no incluye duenios ni familiares; "ocupados"
#     de Argentina si. Por eso las clases de hasta 10 ocupados no son comparables
#     y la comparacion se hace entre establecimientos de 11 y mas (10 y mas en
#     Estados Unidos).
#   - En Estados Unidos, en 1967 y 1972, los establecimientos de empresas de una
#     sola planta con menos de 10 empleados no recibieron formulario: su valor
#     agregado esta estimado con promedios de la industria.
#   - La remuneracion argentina es la de los asalariados. Dividida por ocupados
#     subestima el salario de las clases chicas, donde hay muchos no asalariados.
#   - La relacion remuneracion / valor agregado no es comparable ENTRE censos
#     (cambian las definiciones); si lo es entre tamanios dentro de cada censo.
#   - 1993: 15 de las 22 divisiones y cortes en 150 ocupados en vez de 100.
# =============================================================================

library(ggplot2)
dir.create("resultados", showWarnings = FALSE)
options(width = 220)

arch_nber <- "datos/nberces5818v1_s1987.csv"
if (!file.exists(arch_nber)) download.file("https://data.nber.org/nberces/nberces5818v1/nberces5818v1_s1987.csv", arch_nber, mode = "wb")
n <- read.csv(arch_nber); n <- n[n$year >= 1958 & n$year <= 1993, ]
beta <- 1.5 * sum(n$pay, na.rm = TRUE) / sum(n$vadd, na.rm = TRUE)
n$s2 <- n$sic %/% 100
us2 <- aggregate(cbind(pay, vadd) ~ s2, data = n, FUN = sum)
beta2 <- setNames(1.5 * us2$pay / us2$vadd, us2$s2)
sigma <- 3; rho <- (sigma - 1) / sigma

# Ganancia de igualar el producto marginal del trabajo entre grupos (igual que en los pasos 7 y 8)
#   va: valor agregado de cada grupo; trab: trabajo de cada grupo (ocupados o masa salarial)
gan <- function(va, trab, b = beta) {
  w <- va / sum(va); l <- trab / sum(trab)
  lo <- (w / l^(b * rho))^(1 / (1 - b * rho)); lo <- lo / sum(lo)
  100 * (sum(w / l^(b * rho) * lo^(b * rho))^(1 / rho) - 1)
}
rel <- function(x, y) (x / y) / (sum(x) / sum(y))          # cociente de cada clase sobre el del total

# -----------------------------------------------------------------------------
# A. Estados Unidos
# -----------------------------------------------------------------------------
ids <- c("63" = 2722958, "67" = 2722959, "72" = 2722960)
leer_eeuu <- function(anio) {
  arch <- paste0("datos/eeuu_SIZ", anio, "MOD.txt")
  if (!file.exists(arch)) download.file(paste0("https://dataverse.harvard.edu/api/access/datafile/", ids[anio]), arch, mode = "wb")
  ln <- readLines(arch, warn = FALSE); ln <- ln[nchar(trimws(ln)) > 0]
  num <- function(desde, ancho) { v <- suppressWarnings(as.numeric(trimws(substr(ln, desde, desde + ancho - 1)))); v[is.na(v) | v < 0] <- 0; v }
  if (anio == "63") {            # establecimientos, empleados, salarios, valor agregado: 10 columnas cada uno desde la 11
    d <- data.frame(sic = num(1, 4), cl = num(5, 4), emp = num(21, 10), pay = num(31, 10), va = num(41, 10))
  } else if (anio == "67") {     # sic 1-4, clase 5-7; desde la columna 10: anchos 7,7,8,7,7,7,8
    d <- data.frame(sic = num(1, 4), cl = num(5, 3), emp = num(17, 7), pay = num(24, 8), va = num(53, 8))
  } else {                       # 1972: sic 1-4, clase 5-6; desde la columna 8: anchos 7,7,8,7,7,8,8
    d <- data.frame(sic = num(1, 4), cl = num(5, 2), emp = num(15, 7), pay = num(22, 8), va = num(52, 8))
    d$sic <- ifelse(d$sic == 0, 1, ifelse(d$sic %% 100 == 0, d$sic / 100, d$sic))   # 0 = toda la industria; 2000 = grupo 20
  }
  d <- d[d$cl >= 1 & d$cl <= 10, ]
  # clases de empleo: 1 = 1 a 4; 2 = 5 a 9; 3 = 10 a 19; 4 = 20 a 49; 5 = 50 a 99; 6 a 10 = 100 y mas
  d$c5 <- c(1, 2, 3, 3, 4, 5, 5, 5, 5, 5)[d$cl]
  d
}
nom_us <- c("1 a 4", "5 a 9", "10 a 49", "50 a 99", "100 y mas")
tabla21 <- data.frame(); us <- list()
for (anio in c("63", "67", "72")) {
  d <- leer_eeuu(anio)
  g <- aggregate(cbind(emp, pay, va) ~ c5, data = d[d$sic == 1, ], FUN = sum)
  us[[anio]] <- g
  # dentro de los 20 grupos a 2 digitos
  f <- data.frame()
  for (s in 20:39) {
    z <- d[d$sic == s & d$emp > 0 & d$va > 0, ]; if (nrow(z) == 0) next
    z <- aggregate(cbind(emp, pay, va) ~ c5, data = z, FUN = sum)
    f <- rbind(f, data.frame(va = sum(z$va), g = gan(z$va, z$emp, beta2[as.character(s)])))
  }
  dentro <- 100 * (exp(sum(f$va / sum(f$va) * log(1 + f$g / 100))) - 1)
  tabla21 <- rbind(tabla21, data.frame(anio = paste0("19", anio), clase = nom_us,
      empleo_pct = round(100 * g$emp / sum(g$emp), 1),
      va_por_empleado_relativo = round(rel(g$va, g$emp), 2),
      salario_por_empleado_relativo = round(rel(g$pay, g$emp), 2),
      salario_sobre_va = round(g$pay / g$va, 3),
      ganancia_empleados = round(gan(g$va, g$emp), 1),
      ganancia_masa_salarial = round(gan(g$va, g$pay), 1),
      ganancia_dentro_2_digitos = round(dentro, 1)))
}
cat("\n=== TABLA 21. Estados Unidos: valor agregado y salarios segun tamanio del establecimiento ===\n")
cat("(relativo = promedio de la industria igual a 1; las tres ganancias son un numero por anio, en % del producto industrial)\n")
print(tabla21, row.names = FALSE)

# -----------------------------------------------------------------------------
# B. Argentina: remuneraciones, fuerza motriz y asalariados
# -----------------------------------------------------------------------------
nombres <- c("Hasta 5", "6 a 10", "11 a 50", "51 a 100", "Mas de 100")
a63 <- read.csv("datos/cne1963_escala_ocupacion.csv"); a63 <- a63[!is.na(a63$clase), ]
d63 <- data.frame(g = 0, cl = a63$clase, pers = as.numeric(a63$personal_total) * a63$establecimientos_cuadro14 / a63$establecimientos_cuadro5,
                  va = a63$valor_agregado, rem = NA)
a <- read.csv("datos/cne1974_division_tamanio.csv")
d73 <- data.frame(g = a$division, cl = a$clase, pers = a$personal_total,
                  va = a$valor_agregado_neto_impuestos_internos + a$impuestos_internos, rem = a$remuneracion_al_trabajo)
b <- read.csv("datos/cne1985_cuadro6_division_tamanio.csv"); b <- b[b$escala > 0, ]
d84 <- data.frame(g = b$division, cl = b$escala, pers = b$personal_total, va = b$valor_agregado_censal, rem = b$remuneracion, hp = b$fuerza_motriz_hp)
c3 <- read.csv("datos/cne1994_cuadro3_division_tamanio.csv")
c3 <- c3[c3$orden_tamanio >= 0 & c3$verificado == 1 & c3$division %in% c(15, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 32, 34, 36), ]
s <- c3$orden_tamanio
d93 <- data.frame(g = c3$division, cl = ifelse(s <= 2, 1, ifelse(s == 3, 2, ifelse(s <= 6, 3, ifelse(s == 7, 4, 5)))),
                  pers = c3$puestos_total, va = c3$valor_agregado, rem = c3$remuneraciones, asal = c3$puestos_asalariados)
porclase <- function(d) { v <- setdiff(names(d), c("g", "cl")); x <- aggregate(d[, v], by = list(cl = d$cl), FUN = function(z) sum(z, na.rm = TRUE)); x[order(x$cl), ] }
ar <- list("1963" = porclase(d63), "1973" = porclase(d73), "1984" = porclase(d84), "1993" = porclase(d93))
ar[["1963"]]$rem <- NA                      # el cuadro de 1963 por escala no trae remuneraciones

tabla22 <- data.frame()
for (k in c("1973", "1984", "1993")) {
  g <- ar[[k]]
  tabla22 <- rbind(tabla22, data.frame(censo = k, clase = nombres,
      empleo_pct = round(100 * g$pers / sum(g$pers), 1),
      va_por_ocupado_relativo = round(rel(g$va, g$pers), 2),
      remuneracion_por_ocupado_relativa = round(rel(g$rem, g$pers), 2),
      remuneracion_sobre_va = round(g$rem / g$va, 3),
      hp_por_ocupado_relativo = if (k == "1984") round(rel(g$hp, g$pers), 2) else NA,
      va_por_hp_relativo = if (k == "1984") round(rel(g$va, g$hp), 2) else NA,
      asalariados_pct = if (k == "1993") round(100 * g$asal / g$pers) else NA,
      remuneracion_por_asalariado_relativa = if (k == "1993") round(rel(g$rem, g$asal), 2) else NA,
      ganancia_ocupados = round(gan(g$va, g$pers), 1),
      ganancia_masa_salarial = round(gan(g$va, g$rem), 1)))
}
cat("\n=== TABLA 22. Argentina: valor agregado, remuneraciones y fuerza motriz segun tamanio ===\n")
cat("(relativo = promedio del censo igual a 1; las dos ganancias son un numero por censo)\n")
print(tabla22, row.names = FALSE)

# 1984: cuanto de la brecha entre grandes y medianos se explica por la fuerza motriz por ocupado
g <- ar[["1984"]]; alfa <- 1 - beta
ptf_ocup <- (g$va / (g$hp^alfa * g$pers^(1 - alfa))) / (sum(g$va) / (sum(g$hp)^alfa * sum(g$pers)^(1 - alfa)))
ptf_masa <- (g$va / (g$hp^alfa * g$rem^(1 - alfa)))  / (sum(g$va) / (sum(g$hp)^alfa * sum(g$rem)^(1 - alfa)))
cat("\n1984, producto por unidad de insumo (capital = fuerza motriz, exponente", round(alfa, 2), "), relativo al total:\n")
print(data.frame(clase = nombres, trabajo_ocupados = round(ptf_ocup, 2), trabajo_masa_salarial = round(ptf_masa, 2)), row.names = FALSE)

# -----------------------------------------------------------------------------
# C. Comparacion entre establecimientos de 11 y mas ocupados, y contrafacticos
# -----------------------------------------------------------------------------
fila <- function(pais, anio, va, trab, sal, otro_va = NULL, otro_trab = NULL) {
  i <- 3:5; r <- va / trab; w <- sal / trab
  data.frame(pais = pais, anio = anio,
     va_grandes_sobre_medianos = round(r[5] / r[3], 2),
     salario_grandes_sobre_medianos = round(w[5] / w[3], 2),
     empleo_en_hasta_10_pct = round(100 * sum(trab[1:2]) / sum(trab), 1),
     ganancia_todas_las_clases = round(gan(va, trab), 1),
     ganancia_11_y_mas = round(gan(va[i], trab[i]), 1),
     ganancia_11_y_mas_masa_salarial = if (all(is.na(sal))) NA else round(gan(va[i], sal[i]), 1),
     # contrafactico: el empleo de este pais con el perfil de valor agregado por ocupado del otro
     ganancia_con_perfil_del_otro_pais = if (is.null(otro_va)) NA else round(gan(trab * otro_va / otro_trab, trab), 1))
}
ref <- c("1963" = "63", "1973" = "72", "1984" = "72", "1993" = "72")     # anio de Estados Unidos que se usa de referencia
tabla23 <- data.frame()
for (k in names(ar)) { g <- ar[[k]]; u <- us[[ref[k]]]; tabla23 <- rbind(tabla23, fila("Argentina", k, g$va, g$pers, g$rem, u$va, u$emp)) }
ref_us <- c("63" = "1963", "67" = "1973", "72" = "1973")
for (k in names(us)) { u <- us[[k]]; g <- ar[[ref_us[k]]]; tabla23 <- rbind(tabla23, fila("Estados Unidos", paste0("19", k), u$va, u$emp, u$pay, g$va, g$pers)) }
cat("\n=== TABLA 23. Argentina y Estados Unidos ===\n")
cat("(grandes = mas de 100 ocupados; medianos = 11 a 50, o 10 a 49 en Estados Unidos; ganancias en % del producto industrial)\n")
cat("(contrafactico: Argentina con el perfil de EE.UU. de 1963 o 1972; EE.UU. con el perfil argentino de 1963 o 1973)\n")
print(tabla23, row.names = FALSE)

# -----------------------------------------------------------------------------
# D. Pruebas sobre 1973-1984, con las 45 celdas division x tamanio
# -----------------------------------------------------------------------------
celdas <- function(d) {
  x <- aggregate(cbind(pers, va, rem) ~ g + cl, data = d, FUN = sum)
  x$lv <- log((x$va / x$pers) / (sum(x$va) / sum(x$pers))); x$lw <- log((x$rem / x$pers) / (sum(x$rem) / sum(x$pers))); x
}
m <- merge(celdas(d73), celdas(d84[, c("g", "cl", "pers", "va", "rem")]), by = c("g", "cl"), suffixes = c("73", "84"))
m <- m[is.finite(m$lv73) & is.finite(m$lv84), ]
dp <- function(v, w) sqrt(sum(w * (v - sum(w * v) / sum(w))^2) / sum(w))     # desvio ponderado por empleo
r1 <- lm(lv84 ~ lv73, data = m); r1p <- lm(lv84 ~ lv73, data = m, weights = pers73); r2 <- lm(lw84 ~ lw73, data = m); r2p <- lm(lw84 ~ lw73, data = m, weights = pers73)
tabla24 <- data.frame(
  prueba = c("1. Valor agregado por ocupado, 1984 sobre 1973", "1. Idem, ponderado por empleo de 1973",
             "2. Remuneracion por ocupado, 1984 sobre 1973", "2. Idem, ponderado por empleo de 1973"),
  celdas = nrow(m),
  pendiente = round(c(coef(r1)[2], coef(r1p)[2], coef(r2)[2], coef(r2p)[2]), 2),
  error_estandar = round(c(summary(r1)$coef[2, 2], summary(r1p)$coef[2, 2], summary(r2)$coef[2, 2], summary(r2p)$coef[2, 2]), 2),
  R2 = round(c(summary(r1)$r.squared, summary(r1p)$r.squared, summary(r2)$r.squared, summary(r2p)$r.squared), 2),
  correlacion_de_rangos = round(c(cor(m$lv73, m$lv84, method = "spearman"), NA, cor(m$lw73, m$lw84, method = "spearman"), NA), 2),
  desvio_1973 = round(c(dp(m$lv73, m$pers73), NA, dp(m$lw73, m$pers73), NA), 3),
  desvio_1984 = round(c(dp(m$lv84, m$pers84), NA, dp(m$lw84, m$pers84), NA), 3))
cat("\n=== TABLA 24. 1973-1984: se estiro el mismo orden? esta en los salarios? ===\n")
cat("(pendiente mayor que 1 = las diferencias de 1973 se ampliaron; cerca de 1 = se mantuvieron)\n")
print(tabla24, row.names = FALSE)
gr73 <- ar[["1973"]]; gr84 <- ar[["1984"]]
cat("\nRemuneracion / valor agregado en establecimientos de mas de 100 ocupados: 1973", round(gr73$rem[5] / gr73$va[5], 3), "| 1984", round(gr84$rem[5] / gr84$va[5], 3),
    "\nIdem en los de 11 a 50: 1973", round(gr73$rem[3] / gr73$va[3], 3), "| 1984", round(gr84$rem[3] / gr84$va[3], 3), "\n")

write.csv(tabla21, "resultados/tabla21_eeuu_tamanio.csv", row.names = FALSE)
write.csv(tabla22, "resultados/tabla22_argentina_salarios_tamanio.csv", row.names = FALSE)
write.csv(tabla23, "resultados/tabla23_argentina_eeuu.csv", row.names = FALSE)
write.csv(tabla24, "resultados/tabla24_pruebas_1973_1984.csv", row.names = FALSE)

# -----------------------------------------------------------------------------
# Figuras
# -----------------------------------------------------------------------------
# Figura 11: valor agregado por ocupado segun tamanio, con la clase de 11 a 50 igual a 1
base3 <- function(va, trab) { r <- va / trab; r / r[3] }
f11 <- rbind(
  data.frame(serie = "Argentina 1963", cl = 1:5, y = base3(ar[["1963"]]$va, ar[["1963"]]$pers)),
  data.frame(serie = "Argentina 1973", cl = 1:5, y = base3(ar[["1973"]]$va, ar[["1973"]]$pers)),
  data.frame(serie = "Argentina 1984", cl = 1:5, y = base3(ar[["1984"]]$va, ar[["1984"]]$pers)),
  data.frame(serie = "Argentina 1993", cl = 1:5, y = base3(ar[["1993"]]$va, ar[["1993"]]$pers)),
  data.frame(serie = "Estados Unidos 1972", cl = 1:5, y = base3(us[["72"]]$va, us[["72"]]$emp)))
g11 <- ggplot(f11, aes(cl, y, group = serie, colour = serie, linetype = serie, linewidth = serie)) +
  geom_hline(yintercept = 1, colour = "grey70") + geom_line() + geom_point(size = 2.3) +
  scale_x_continuous(breaks = 1:5, labels = c("Hasta 5", "6 a 10", "11 a 50", "51 a 100", "M\u00e1s de 100")) +
  scale_colour_manual(values = c("Argentina 1963" = "#940028", "Argentina 1973" = "#000000", "Argentina 1984" = "#7F7F7F",
                                 "Argentina 1993" = "#BFBFBF", "Estados Unidos 1972" = "#1F4E79")) +
  scale_linetype_manual(values = c("Argentina 1963" = "solid", "Argentina 1973" = "solid", "Argentina 1984" = "dashed",
                                   "Argentina 1993" = "dotted", "Estados Unidos 1972" = "solid")) +
  scale_linewidth_manual(values = c("Argentina 1963" = 0.9, "Argentina 1973" = 0.9, "Argentina 1984" = 0.9, "Argentina 1993" = 0.9, "Estados Unidos 1972" = 1.5)) +
  labs(title = "Valor agregado por ocupado seg\u00fan el tama\u00f1o: Argentina y Estados Unidos",
       subtitle = "Establecimientos de 11 a 50 ocupados = 1",
       x = "Ocupados por establecimiento", y = NULL,
       caption = "Fuente: elaboraci\u00f3n propia con datos de los censos econ\u00f3micos argentinos (INDEC) y del Census of Manufactures de 1972.\nEn Estados Unidos las clases son 1 a 4, 5 a 9, 10 a 49, 50 a 99 y 100 y m\u00e1s, y el empleo no incluye due\u00f1os ni familiares.") +
  theme_minimal(base_size = 13) +
  theme(panel.grid.minor = element_blank(), legend.position = "bottom", legend.title = element_blank(),
        plot.title = element_text(face = "bold"), plot.caption = element_text(hjust = 0))
ggsave("resultados/fig11_tamanio_argentina_eeuu.png", g11, width = 8.5, height = 5.4, dpi = 300, bg = "white")

# Figura 12: valor agregado y remuneracion por ocupado segun tamanio (11 a 50 = 1)
panel <- function(nombre, va, trab, sal) rbind(
  data.frame(panel = nombre, cl = 1:5, variable = "va", y = base3(va, trab)),
  data.frame(panel = nombre, cl = 1:5, variable = "rem", y = base3(sal, trab)))
f12 <- rbind(panel("Argentina 1973", ar[["1973"]]$va, ar[["1973"]]$pers, ar[["1973"]]$rem),
             panel("Argentina 1984", ar[["1984"]]$va, ar[["1984"]]$pers, ar[["1984"]]$rem),
             panel("Argentina 1993", ar[["1993"]]$va, ar[["1993"]]$pers, ar[["1993"]]$rem),
             panel("Estados Unidos 1972", us[["72"]]$va, us[["72"]]$emp, us[["72"]]$pay))
etiq <- c(va = "Valor agregado por ocupado", rem = "Remuneraci\u00f3n por ocupado")
g12 <- ggplot(f12, aes(cl, y, group = variable, colour = variable, linetype = variable)) +
  geom_hline(yintercept = 1, colour = "grey70") + geom_line(linewidth = 1) + geom_point(size = 2.2) +
  facet_wrap(~panel, nrow = 1) +
  scale_x_continuous(breaks = 1:5, labels = c("1-5", "6-10", "11-50", "51-100", "+100")) +
  scale_colour_manual(values = c(va = "#940028", rem = "#000000"), labels = etiq, breaks = c("va", "rem")) +
  scale_linetype_manual(values = c(va = "solid", rem = "dashed"), labels = etiq, breaks = c("va", "rem")) +
  labs(title = "Valor agregado y remuneraci\u00f3n por ocupado seg\u00fan el tama\u00f1o",
       subtitle = "Establecimientos de 11 a 50 ocupados = 1",
       x = "Ocupados por establecimiento", y = NULL,
       caption = "Fuente: elaboraci\u00f3n propia con datos de los censos econ\u00f3micos de 1974, 1985 y 1994 (INDEC) y del Census of Manufactures de 1972.\nLa remuneraci\u00f3n es la de los asalariados; en las clases de hasta 10 ocupados hay muchos no asalariados.") +
  theme_minimal(base_size = 12) +
  theme(panel.grid.minor = element_blank(), legend.position = "bottom", legend.title = element_blank(),
        plot.title = element_text(face = "bold"), plot.caption = element_text(hjust = 0), strip.text = element_text(face = "bold"))
ggsave("resultados/fig12_valor_agregado_y_remuneracion.png", g12, width = 10, height = 5, dpi = 300, bg = "white")

cat("\nListo. Tablas 21 a 24 y figuras 11 y 12 guardadas en 'resultados'.\n")
