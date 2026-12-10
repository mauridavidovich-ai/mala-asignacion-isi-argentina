# 34. Controles del dato por tamaño de 1993.
# a) Elasticidad al tamaño del valor de producción, del valor agregado y de la remuneración por ocupado en 1973, 1984 y 1993, con efectos fijos
#    de división: el valor de producción no depende de la definición de valor agregado, que cambia entre censos (censal en 1974 y 1985; bruto en 1994).
# b) Lo mismo en las divisiones 33, 34, 36 y 37, que tienen todas sus divisiones de la CIIU Rev. 3 completas en 1993.
# c) Empleo y establecimientos por tamaño en 1973, 1984 y 1993. Para 1993: porcentajes del cuadro III del tomo 5 del CNE 1994
#    por los totales de unidades productivas del mismo tomo (90.386 locales y 1.009.483 puestos: suma de las once clases de tamano del cuadro 3, datos/cne1994_cuadro3_total_por_tamanio_del_local.csv).
# Uso: Rscript 34_controles_1993_produccion_y_empleo_por_tamanio.R cne1974_division_tamanio.csv cne1985_cuadro6_division_tamanio.csv cne1994_cuadro3_division_tamanio.csv salida
args <- commandArgs(trailingOnly = TRUE); f74 <- args[1]; f85 <- args[2]; f94 <- args[3]; out <- args[4]; dir.create(out, showWarnings = FALSE, recursive = TRUE)
R3 <- c("15" = 31, "16" = 31, "17" = 32, "18" = 32, "19" = 32, "20" = 33, "36" = 33, "21" = 34, "22" = 34, "23" = 35, "24" = 35, "25" = 35, "26" = 36,
        "27" = 37, "28" = 38, "29" = 38, "30" = 38, "31" = 38, "32" = 38, "33" = 38, "34" = 38, "35" = 38)
a <- read.csv(f74); a <- data.frame(d = a$division, k = a$clase, e = a$establecimientos, p = a$personal_total, w = a$remuneracion_al_trabajo,
                                    va = a$valor_agregado_neto_impuestos_internos + a$impuestos_internos, vp = NA_real_); a$g <- a$d
b <- read.csv(f85); b <- b[b$escala > 0, ]; b <- data.frame(d = b$division, k = b$escala, e = b$establecimientos, p = b$personal_total, w = b$remuneracion, va = b$valor_agregado_censal, vp = b$valor_produccion); b$g <- b$d
c0 <- read.csv(f94); c0 <- c0[c0$orden_tamanio >= 0, ]; c0$con <- !is.na(c0$valor_agregado) & !is.na(c0$puestos_total) & !is.na(c0$remuneraciones)
comp <- tapply(c0$con, c0$division, all); c0 <- c0[c0$division %in% as.integer(names(comp)[comp]), ]
cc <- data.frame(d = unname(R3[as.character(c0$division)]), k = c0$orden_tamanio, e = c0$locales, p = c0$puestos_total, w = c0$remuneraciones, va = c0$valor_agregado, vp = c0$valor_produccion, g = c0$division)

# pendiente con efectos fijos de g, ponderada por personal; error agrupado por g
ef <- function(x, num, den = "p") {
  if (all(is.na(x[[num]])) || all(is.na(x[[den]]))) return(c(NA, NA))
  x <- x[which(x$e > 0 & x$p > 0 & x[[num]] > 0 & x[[den]] > 0), ]; lx <- log(x$p / x$e); ly <- log(x[[num]] / x[[den]]); wt <- x$p
  dm <- function(v) v - ave(v * wt, x$g, FUN = sum) / ave(wt, x$g, FUN = sum)
  X <- dm(lx); Y <- dm(ly); bt <- sum(wt * X * Y) / sum(wt * X * X); u <- Y - bt * X
  sc <- tapply(wt * X * u, x$g, sum); G <- length(sc); n <- nrow(x)
  c(bt, sqrt(sum(sc^2)) / sum(wt * X * X) * sqrt(G / (G - 1) * (n - 1) / (n - G - 1)))
}
comparables <- c(33, 34, 36, 37)
muestras <- list("1973, 11 y mas" = a[a$k >= 3, ], "1984, 11 y mas" = b[b$k >= 3, ], "1993, 11 y mas (15 divisiones completas)" = cc[cc$k >= 4, ],
                 "1973, 11 y mas, divisiones 33, 34, 36 y 37" = a[a$k >= 3 & a$d %in% comparables, ], "1984, 11 y mas, divisiones 33, 34, 36 y 37" = b[b$k >= 3 & b$d %in% comparables, ],
                 "1993, 11 y mas, divisiones 33, 34, 36 y 37" = cc[cc$k >= 4 & cc$d %in% comparables, ], "1973, todas las clases" = a, "1984, todas las clases" = b, "1993, todas las clases" = cc)
Fe <- do.call(rbind, lapply(names(muestras), function(m) {
  x <- muestras[[m]]; r <- data.frame(muestra = m)
  for (v in list(c("produccion_por_ocupado", "vp", "p"), c("valor_agregado_por_ocupado", "va", "p"), c("remuneracion_por_ocupado", "w", "p"), c("valor_agregado_sobre_produccion", "va", "vp"))) {
    s <- ef(x, v[2], v[3]); r[[v[1]]] <- round(s[1], 3); r[[paste0("ee_", v[1])]] <- round(s[2], 3)
  }
  r }))
print(Fe); write.csv(Fe, file.path(out, "elasticidades_al_tamanio_produccion_valor_agregado_y_remuneracion.csv"), row.names = FALSE, na = "")
vv <- function(x, anio) { s <- aggregate(x[, c("va", "vp")], by = list(k = x$k), FUN = sum, na.rm = TRUE); data.frame(k = s$k, va_sobre_produccion = round(s$va / s$vp, 4), anio = anio) }
V <- rbind(vv(b, 1984), vv(cc, 1993)); print(V); write.csv(V, file.path(out, "valor_agregado_sobre_produccion_por_clase_1984_1993.csv"), row.names = FALSE)

e73 <- aggregate(a[, c("e", "p")], by = list(k = a$k), FUN = sum); e84 <- aggregate(b[, c("e", "p")], by = list(k = b$k), FUN = sum)
cl <- function(z, col) c(sum(z[[col]][z$k %in% 1:2]), z[[col]][z$k == 3], sum(z[[col]][z$k %in% 4:5]), z[[col]][z$k == 5])
Te <- data.frame(tamanio = c("hasta 10", "11 a 50", "51 y mas", "mas de 100 (1993: mas de 150)"), personal_1973 = cl(e73, "p"), personal_1984 = cl(e84, "p"),
                 puestos_1993 = 1009483 * c(22.4, 24.5, 53.1, 34.3) / 100, establecimientos_1973 = cl(e73, "e"), establecimientos_1984 = cl(e84, "e"), locales_1993 = 90386 * c(83.6, 12.9, 3.5, 1.0) / 100)
Te$cambio_personal_1973_1984_pct <- 100 * (Te$personal_1984 / Te$personal_1973 - 1); Te$cambio_personal_1984_1993_pct <- 100 * (Te$puestos_1993 / Te$personal_1984 - 1)
Te$participacion_1973_pct <- 100 * Te$personal_1973 / sum(e73$p); Te$participacion_1984_pct <- 100 * Te$personal_1984 / sum(e84$p); Te$participacion_1993_pct <- 100 * Te$puestos_1993 / 1009483
Te[-1] <- round(Te[-1], 1); print(Te); cat("Total 1984-1993:", round(100 * (1009483 / sum(e84$p) - 1), 1), "%\n")
write.csv(Te, file.path(out, "empleo_y_establecimientos_por_tamanio_1973_1984_1993.csv"), row.names = FALSE)
