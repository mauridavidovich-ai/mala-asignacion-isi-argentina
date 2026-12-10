# =============================================================================
# Proyecto final Macro III (MAE UCEMA) - Mauricio Davidovich
# Paso 2: dispersion del valor agregado por ocupado entre las 79 ramas de la
#         industria manufacturera, censo por censo (1914-2003)
# Datos: Base de Informacion Industrial Censal de la Argentina (BIICA),
#        Kulfas y Salles (2018), PALP, Escuela de Economia y Negocios, UNSAM.
#        Se descarga de https://www.unsam.edu.ar/escuelas/eeyn/centros/palp/base.php
#        y se guarda como "datos/BIICA.xlsx".
# Como correrlo: igual que el paso 1 (carpeta del proyecto como directorio de trabajo).
# =============================================================================

library(readxl)
library(ggplot2)
dir.create("resultados", showWarnings = FALSE)
arch <- "datos/BIICA.xlsx"
if (!file.exists(arch)) stop("Falta el archivo datos/BIICA.xlsx (ver encabezado del script).")

censos <- c(1914, 1935, 1946, 1953, 1963, 1973, 1984, 1993, 2003)   # 1895 no tiene valor agregado

# ---- 1. Lectura -------------------------------------------------------------
# Cada hoja tiene un primer bloque con las 79 ramas (las filas con letra en la
# segunda columna) y despues un resumen por division. Nos quedamos con las ramas.
leer_tabla <- function(hoja) {
  d <- as.data.frame(suppressMessages(read_excel(arch, sheet = hoja, col_names = FALSE, col_types = "text")))
  d <- d[4:nrow(d), 1:13]
  names(d) <- c("division", "letra", "rama", "1895", censos)
  d <- d[!is.na(d$rama), ]
  totales <- which(trimws(d$rama) == "INDUSTRIA MANUFACTURERA")
  d <- d[totales[1]:(totales[2] - 1), ]          # primer bloque
  d <- d[!is.na(d$letra), ]                      # solo ramas
  for (a in as.character(censos)) d[[a]] <- suppressWarnings(as.numeric(d[[a]]))
  d$rama <- trimws(d$rama)
  d
}
ocupados <- leer_tabla("TABLA 2")     # personas ocupadas
va       <- leer_tabla("TABLA 3")     # valor agregado, % del total de la industria
stopifnot(nrow(ocupados) == 79, nrow(va) == 79, all(ocupados$letra == va$letra))

# ---- 2. Medidas -------------------------------------------------------------
# s = participacion de la rama en el valor agregado; l = participacion en el empleo
# s / l = valor agregado por ocupado de la rama en relacion con el promedio industrial
medidas <- function(filas, etiqueta) {
  out <- data.frame()
  for (a in as.character(censos)) {
    s <- va[[a]][filas]; l <- ocupados[[a]][filas]
    ok <- !is.na(s) & !is.na(l) & s > 0 & l > 0
    s <- s[ok] / sum(s[ok]); l <- l[ok] / sum(l[ok])
    r <- log(s / l)
    theil  <- sum(s * r)                                  # 0 = sin brechas
    desvio <- sqrt(sum(l * (r - sum(l * r))^2))           # desvio estandar ponderado por empleo
    o <- order(r); acum <- cumsum(l[o])
    p90 <- r[o][which(acum >= 0.9)[1]]; p10 <- r[o][which(acum >= 0.1)[1]]
    out <- rbind(out, data.frame(muestra = etiqueta, censo = as.numeric(a), ramas = sum(ok),
                                 theil = theil, desvio_log = desvio, p90_p10 = exp(p90 - p10)))
  }
  out
}

todas <- rep(TRUE, 79)
# Robustez 1: sin refinacion de petroleo ni tabaco (su valor agregado incluye impuestos
# internos y son muy intensivas en capital; pesan mucho en el indice con poco empleo)
sin_pt <- !(grepl("REFINACI", va$rama) | grepl("TABACO", va$rama))
# Robustez 2: solo las ramas con datos en todos los censos de 1935 a 1993
anios_bal <- as.character(c(1935, 1946, 1953, 1963, 1973, 1984, 1993))
balanceado <- apply(va[, anios_bal] > 0 & ocupados[, anios_bal] > 0, 1, function(x) all(x) & !any(is.na(x)))

tabla4 <- rbind(medidas(todas, "Todas las ramas"),
                medidas(sin_pt, "Sin petroleo ni tabaco"),
                medidas(balanceado & sin_pt, "Panel balanceado, sin petroleo ni tabaco"))
tabla4[, 4:6] <- round(tabla4[, 4:6], 3)
cat("\n=== TABLA 4. Dispersion del valor agregado por ocupado entre ramas industriales ===\n")
print(tabla4, row.names = FALSE)
write.csv(tabla4, "resultados/tabla4_dispersion_ramas.csv", row.names = FALSE)

# Tabla 5: las ramas que mas se alejan del promedio en cada censo
cat("\n=== TABLA 5. Ramas con mayor y menor valor agregado por ocupado (promedio = 1) ===\n")
tabla5 <- data.frame()
for (a in as.character(c(1935, 1953, 1963, 1973, 1984, 1993))) {
  s <- va[[a]] / sum(va[[a]], na.rm = TRUE); l <- ocupados[[a]] / sum(ocupados[[a]], na.rm = TRUE)
  d <- data.frame(censo = a, rama = va$rama, empleo_pct = round(100 * l, 1), va_pct = round(100 * s, 1), relativo = round(s / l, 2))
  d <- d[!is.na(d$relativo) & d$empleo_pct >= 0.5, ]
  d <- d[order(-d$relativo), ]
  tabla5 <- rbind(tabla5, head(d, 3), tail(d, 3))
}
print(tabla5, row.names = FALSE)
write.csv(tabla5, "resultados/tabla5_ramas_extremas.csv", row.names = FALSE)

# ---- 3. Figura --------------------------------------------------------------
g <- tabla4[tabla4$muestra != "Panel balanceado, sin petroleo ni tabaco" & tabla4$censo >= 1935 & tabla4$censo <= 1993, ]
g$muestra <- ifelse(g$muestra == "Todas las ramas", "Todas las ramas", "Sin petr\u00f3leo ni tabaco")
f4 <- ggplot(g, aes(censo, desvio_log, color = muestra)) +
  annotate("rect", xmin = 1953, xmax = 1963, ymin = -Inf, ymax = Inf, fill = "grey92") +
  geom_line(linewidth = 1.1) + geom_point(size = 2.5) +
  scale_color_manual(values = c("Todas las ramas" = "#A6A6A6", "Sin petr\u00f3leo ni tabaco" = "#940028")) +
  scale_x_continuous(breaks = c(1935, 1946, 1953, 1963, 1973, 1984, 1993)) +
  labs(title = "Dispersi\u00f3n del valor agregado por ocupado entre ramas industriales",
       subtitle = "Desv\u00edo est\u00e1ndar del logaritmo, ponderado por empleo. Censos industriales, 79 ramas",
       x = NULL, y = NULL,
       caption = "Fuente: elaboraci\u00f3n propia con datos de la BIICA (Kulfas y Salles, 2018).") +
  theme_minimal(base_size = 13) +
  theme(panel.grid.minor = element_blank(), panel.grid.major.x = element_blank(),
        legend.position = "bottom", legend.title = element_blank(), plot.title = element_text(face = "bold"))
ggsave("resultados/fig4_dispersion_ramas.png", f4, width = 8, height = 5, dpi = 300, bg = "white")

cat("\nListo. Tablas 4 y 5 y figura 4 guardadas en 'resultados'.\n")
