# =============================================================================
# Proyecto final Macro III (MAE UCEMA) - Mauricio Davidovich
# Paso 4: se relacionan las brechas entre ramas con la proteccion de 1969?
# Datos: BIICA (datos/BIICA.xlsx) y Balassa (1982), "Development Strategies in
#        Semi-Industrial Economies", capitulo 5 (Berlinski y Schydlowsky):
#        - datos/balassa1982_tabla5_9.csv: transcripcion de la Tabla 5.9
#          (tipos de cambio por sector a tres digitos, 1969)
#        - datos/concordancia_biica_balassa.csv: correspondencia propia entre
#          las 79 ramas de la BIICA y los sectores de Balassa
# Medida de proteccion: tipo de cambio de mercancia para el mercado interno
#   menos 1 = proteccion nominal (1,78 quiere decir 78 %).
# =============================================================================

library(readxl)
library(ggplot2)
dir.create("resultados", showWarnings = FALSE)
censos <- c(1914, 1935, 1946, 1953, 1963, 1973, 1984, 1993, 2003)

leer_tabla <- function(hoja) {
  d <- as.data.frame(suppressMessages(read_excel("datos/BIICA.xlsx", sheet = hoja, col_names = FALSE, col_types = "text")))
  d <- d[4:nrow(d), 1:13]
  names(d) <- c("division", "letra", "rama", "1895", censos)
  d <- d[!is.na(d$rama), ]
  tot <- which(trimws(d$rama) == "INDUSTRIA MANUFACTURERA")
  d <- d[(tot[1] + 1):(tot[2] - 1), ]
  for (i in seq_len(nrow(d))) if (is.na(d$division[i]) && i > 1) d$division[i] <- d$division[i - 1]   # completa la division
  d <- d[!is.na(d$letra), ]
  for (a in as.character(censos)) d[[a]] <- suppressWarnings(as.numeric(d[[a]]))
  d$clave <- paste0(as.integer(d$division), trimws(d$letra))
  d$rama <- trimws(d$rama)
  d
}
ocupados <- leer_tabla("TABLA 2"); va <- leer_tabla("TABLA 3"); estab <- leer_tabla("TABLA 1")
stopifnot(all(ocupados$clave == va$clave), all(estab$clave == va$clave))

# Proteccion nominal de 1969 para cada rama de la BIICA
t59  <- read.csv("datos/balassa1982_tabla5_9.csv")
conc <- read.csv("datos/concordancia_biica_balassa.csv", stringsAsFactors = FALSE)
stopifnot(all(va$clave %in% conc$rama_biica))
proteccion <- sapply(va$clave, function(k) {
  sectores <- as.numeric(strsplit(conc$sectores_balassa[conc$rama_biica == k], " ")[[1]])
  mean(t59$tipo_cambio_mercancia_mercado_interno[match(sectores, t59$sector_ciiu_rev1)]) - 1
})
excluir <- grepl("REFINACI", va$rama) | grepl("TABACO", va$rama)

# Errores estandar robustos (HC1), calculados a mano para no depender de otros paquetes
robusto <- function(m) {
  X <- model.matrix(m); e <- residuals(m); n <- nrow(X); k <- ncol(X)
  pan <- solve(t(X) %*% X)
  sqrt(diag(pan %*% (t(X) %*% (X * e^2)) %*% pan) * n / (n - k))
}

tabla8 <- data.frame()
for (a in as.character(c(1953, 1963, 1973, 1984, 1993))) {
  s <- va[[a]] / sum(va[[a]], na.rm = TRUE); l <- ocupados[[a]] / sum(ocupados[[a]], na.rm = TRUE)
  d <- data.frame(y = log(s / l), proteccion = proteccion, tamanio = log(ocupados[[a]] / estab[[a]]))
  d <- d[!excluir & is.finite(d$y) & is.finite(d$tamanio), ]
  m1 <- lm(y ~ proteccion, data = d); m2 <- lm(y ~ proteccion + tamanio, data = d)
  tabla8 <- rbind(tabla8, data.frame(censo = a, ramas = nrow(d),
    coef_proteccion = coef(m1)[2], ee = robusto(m1)[2], R2 = summary(m1)$r.squared,
    coef_proteccion_con_tamanio = coef(m2)[2], ee2 = robusto(m2)[2],
    coef_tamanio = coef(m2)[3], ee3 = robusto(m2)[3], R2_b = summary(m2)$r.squared))
}
tabla8[, -(1:2)] <- round(tabla8[, -(1:2)], 3); rownames(tabla8) <- NULL
cat("\n=== TABLA 8. Valor agregado por ocupado relativo (log) y proteccion nominal de 1969 ===\n")
cat("Variable dependiente: log del valor agregado por ocupado de la rama sobre el promedio industrial.\n")
cat("'ee' = error estandar robusto. 'tamanio' = log de ocupados por establecimiento.\n\n")
print(tabla8, row.names = FALSE)
write.csv(tabla8, "resultados/tabla8_regresion_proteccion.csv", row.names = FALSE)

# Figura 6: dispersion para el censo de 1973
a <- "1973"
s <- va[[a]] / sum(va[[a]], na.rm = TRUE); l <- ocupados[[a]] / sum(ocupados[[a]], na.rm = TRUE)
g <- data.frame(y = log(s / l), proteccion = 100 * proteccion, empleo = ocupados[[a]])
g <- g[!excluir & is.finite(g$y), ]
f6 <- ggplot(g, aes(proteccion, y)) +
  geom_hline(yintercept = 0, color = "grey70") +
  geom_point(aes(size = empleo), color = "#940028", alpha = 0.55) +
  geom_smooth(method = "lm", formula = y ~ x, se = TRUE, color = "black", linewidth = 0.8) +
  scale_size_continuous(range = c(1.5, 9), guide = "none") +
  labs(title = "Protecci\u00f3n de 1969 y valor agregado por ocupado en 1973",
       subtitle = "Cada punto es una rama industrial; el tama\u00f1o indica el empleo",
       x = "Protecci\u00f3n nominal en el mercado interno, 1969 (%)",
       y = "Valor agregado por ocupado relativo (log)",
       caption = "Fuente: elaboraci\u00f3n propia con datos de la BIICA y de Balassa (1982), tabla 5.9.") +
  theme_minimal(base_size = 13) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))
ggsave("resultados/fig6_proteccion_brechas.png", f6, width = 8, height = 5, dpi = 300, bg = "white")

cat("\nListo. Tabla 8 y figura 6 guardadas en 'resultados'.\n")
