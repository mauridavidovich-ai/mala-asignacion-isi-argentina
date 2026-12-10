# =============================================================================
# Proyecto final Macro III (MAE UCEMA) - Mauricio Davidovich
# Paso 5: contabilidad del crecimiento con la Penn World Table 10.0
#         (Feenstra, Inklaar y Timmer, 2015)
# Pregunta: la brecha de crecimiento con Espana e Italia es capital o productividad?
# Crecimiento del producto por ocupado = alfa x capital por ocupado
#                                       + (1 - alfa) x capital humano + PTF
# =============================================================================

library(readxl)
dir.create("datos", showWarnings = FALSE); dir.create("resultados", showWarnings = FALSE)
arch <- "datos/pwt100.xlsx"
if (!file.exists(arch)) download.file("https://www.rug.nl/ggdc/docs/pwt100.xlsx", arch, mode = "wb")
p <- as.data.frame(read_excel(arch, sheet = "Data", guess_max = 100000))
p <- p[p$countrycode %in% c("ARG", "ESP", "ITA"), c("countrycode", "year", "rgdpna", "emp", "hc", "rnna", "rtfpna", "labsh")]

crec <- function(x, v, a, b) 100 * log(x[x$year == b, v] / x[x$year == a, v]) / (b - a)   # % anual

cuenta <- function(pais, a, b, alfa = NULL) {
  x <- p[p$countrycode == pais, ]
  x$y <- x$rgdpna / x$emp; x$k <- x$rnna / x$emp
  if (is.null(alfa)) alfa <- 1 - mean(x$labsh[x$year >= a & x$year <= b])   # participacion del capital del pais
  gy <- crec(x, "y", a, b); gk <- crec(x, "k", a, b); gh <- crec(x, "hc", a, b)
  data.frame(pais = pais, periodo = paste0(a, "-", b), alfa = alfa,
             producto_por_ocupado = gy, aporte_capital = alfa * gk,
             aporte_capital_humano = (1 - alfa) * gh,
             ptf = gy - alfa * gk - (1 - alfa) * gh)
}
# La PTF de la base empieza en 1954, por eso el primer periodo arranca ahi.
periodos <- list(c(1954, 1974), c(1974, 1990))
tabla9 <- do.call(rbind, lapply(periodos, function(pp) do.call(rbind, lapply(c("ARG", "ESP", "ITA"), cuenta, a = pp[1], b = pp[2]))))
tabla9b <- do.call(rbind, lapply(periodos, function(pp) do.call(rbind, lapply(c("ARG", "ESP", "ITA"), cuenta, a = pp[1], b = pp[2], alfa = 1/3))))
tabla9[, 3:7] <- round(tabla9[, 3:7], 2); tabla9b[, 3:7] <- round(tabla9b[, 3:7], 2)
cat("\n=== TABLA 9. Contabilidad del crecimiento, % anual (participacion del capital de cada pais) ===\n")
print(tabla9, row.names = FALSE)
cat("\n=== TABLA 9b. Lo mismo con participacion del capital de 1/3 para los tres paises ===\n")
print(tabla9b, row.names = FALSE)
write.csv(tabla9, "resultados/tabla9_contabilidad_crecimiento.csv", row.names = FALSE)
write.csv(tabla9b, "resultados/tabla9b_contabilidad_crecimiento_alfa_comun.csv", row.names = FALSE)
cat("\nListo. Tablas 9 y 9b guardadas en 'resultados'.\n")
