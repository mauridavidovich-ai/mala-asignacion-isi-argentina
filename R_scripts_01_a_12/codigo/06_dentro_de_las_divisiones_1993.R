# =============================================================================
# Proyecto final Macro III (MAE UCEMA) - Mauricio Davidovich
# Paso 6: brechas DENTRO de cada division industrial, entre tamanios de
#         establecimiento, con el Censo Nacional Economico 1994 (datos de 1993)
# Datos: datos/cne1994_cuadro3_division_tamanio.csv. Es una transcripcion del
#        Cuadro 3 del tomo de industria manufacturera del CNE 1994 (INDEC),
#        https://biblioteca.indec.gob.ar/bases/minde/1c1994_5.pdf
#        Se obtuvo por reconocimiento optico y se verifico con las identidades
#        contables del propio cuadro (puestos = asalariados + no asalariados;
#        valor agregado = remuneraciones + impuestos + otros; suma de tamanios
#        = total de la division). Las celdas no verificadas quedan vacias.
#        El codigo de la extraccion esta en codigo/extraccion_cne1994/.
#        Valores en miles de pesos de 1993.
# Tambien usa la base del NBER (ver paso 3) para la participacion del salario.
# =============================================================================

library(ggplot2)
dir.create("resultados", showWarnings = FALSE)
d <- read.csv("datos/cne1994_cuadro3_division_tamanio.csv")
tot <- d[d$orden_tamanio == -1, ]; cel <- d[d$orden_tamanio >= 0, ]

# Nos quedamos con las divisiones en las que todas las celdas estan verificadas
# y la suma de los tamanios coincide con el total de la division.
completas <- c()
for (v in unique(cel$division)) {
  g <- cel[cel$division == v, ]; t <- tot[tot$division == v, ]
  if (all(g$verificado == 1) && t$verificado == 1 &&
      abs(sum(g$valor_agregado) - t$valor_agregado) <= 6 && abs(sum(g$puestos_total) - t$puestos_total) <= 6)
    completas <- c(completas, v)
}
cel <- cel[cel$division %in% completas & cel$puestos_total > 0 & cel$valor_agregado > 0, ]
cat("Divisiones completas y verificadas:", length(completas), "\n")

# Participacion del salario de Estados Unidos por division (igual que en el paso 3)
sic_a_ciiu <- function(sic) {
  a <- sic %/% 100; b <- sic %/% 10
  tabla <- c("20" = 15, "21" = 16, "22" = 17, "23" = 18, "31" = 19, "24" = 20, "26" = 21, "27" = 22,
             "29" = 23, "28" = 24, "30" = 25, "32" = 26, "33" = 27, "34" = 28, "38" = 33, "25" = 36, "39" = 36)
  out <- unname(tabla[as.character(a)])
  out[a == 35] <- ifelse(b[a == 35] == 357, 30, 29)
  out[a == 36] <- ifelse(b[a == 36] == 363, 29, ifelse(b[a == 36] %in% c(365, 366, 367), 32, 31))
  out[a == 37] <- ifelse(b[a == 37] == 371, 34, 35)
  out
}
arch_nber <- "datos/nberces5818v1_s1987.csv"
if (!file.exists(arch_nber)) download.file("https://data.nber.org/nberces/nberces5818v1/nberces5818v1_s1987.csv", arch_nber, mode = "wb")
n <- read.csv(arch_nber); n <- n[n$year >= 1958 & n$year <= 1993, ]; n$division <- sic_a_ciiu(n$sic)
eeuu <- aggregate(cbind(pay, vadd) ~ division, data = n, FUN = sum); eeuu$beta <- 1.5 * eeuu$pay / eeuu$vadd

# Ganancia de reasignar el trabajo entre tamanios dentro de la division, con el
# capital fijo. Supuestos de Hsieh y Klenow: dentro de la division los bienes se
# combinan con elasticidad de sustitucion sigma = 3 y todos usan la misma tecnologia.
sigma <- 3; rho <- (sigma - 1) / sigma
tabla10 <- data.frame()
for (v in completas) {
  g <- cel[cel$division == v, ]; b <- eeuu$beta[eeuu$division == v]
  w <- g$valor_agregado / sum(g$valor_agregado); l <- g$puestos_total / sum(g$puestos_total)
  r <- log(w / l)
  desvio <- sqrt(sum(l * (r - sum(l * r))^2))
  l_opt <- (w / l^(b * rho))^(1 / (1 - b * rho)); l_opt <- l_opt / sum(l_opt)
  ganancia <- 100 * (sum(w / l^(b * rho) * l_opt^(b * rho))^(1 / rho) - 1)
  tabla10 <- rbind(tabla10, data.frame(division = v, celdas = nrow(g), desvio_log = desvio, ganancia_pct = ganancia,
                                       va = sum(g$valor_agregado), empleo = sum(g$puestos_total), beta = b))
}
peso_va <- tabla10$va / sum(tabla10$va); peso_l <- tabla10$empleo / sum(tabla10$empleo)
dentro <- 100 * (exp(sum(peso_va * log(1 + tabla10$ganancia_pct / 100))) - 1)
l_opt <- peso_va * tabla10$beta / sum(peso_va * tabla10$beta)
entre <- 100 * (exp(sum(peso_va * tabla10$beta * log(l_opt / peso_l))) - 1)
imprimir <- tabla10[, c("division", "celdas", "desvio_log", "ganancia_pct")]
imprimir$desvio_log <- round(imprimir$desvio_log, 3); imprimir$ganancia_pct <- round(imprimir$ganancia_pct, 1)
cat("\n=== TABLA 10. Brechas dentro de cada division, entre tamanios de establecimiento, 1993 ===\n")
print(imprimir, row.names = FALSE)
cat(sprintf("\nGanancia potencial DENTRO de las divisiones: %.1f %% del producto industrial\n", dentro))
cat(sprintf("Ganancia potencial ENTRE esas mismas divisiones: %.1f %%\n", entre))
cat(sprintf("Desvio medio dentro de las divisiones (ponderado por empleo): %.3f\n", sum(peso_l * tabla10$desvio_log)))
write.csv(imprimir, "resultados/tabla10_dentro_divisiones_1993.csv", row.names = FALSE)

# Tabla 11 y figura 7: valor agregado por puesto segun tamanio del establecimiento
t11 <- aggregate(cbind(puestos_total, valor_agregado) ~ orden_tamanio + tamanio, data = cel, FUN = sum)
t11 <- t11[order(t11$orden_tamanio), ]
con_asal <- cel[!is.na(cel$puestos_asalariados) & !is.na(cel$remuneraciones), ]      # una celda no tiene el dato de asalariados
sal <- aggregate(cbind(puestos_asalariados, remuneraciones) ~ orden_tamanio, data = con_asal, FUN = sum)
t11 <- merge(t11, sal, by = "orden_tamanio"); t11 <- t11[order(t11$orden_tamanio), ]
t11$empleo_pct <- round(100 * t11$puestos_total / sum(t11$puestos_total), 1)
t11$va_por_puesto <- round(1000 * t11$valor_agregado / t11$puestos_total)
t11$relativo <- round((t11$valor_agregado / t11$puestos_total) / (sum(t11$valor_agregado) / sum(t11$puestos_total)), 2)
t11$salario_medio <- round(1000 * t11$remuneraciones / t11$puestos_asalariados)
cat("\n=== TABLA 11. Valor agregado por puesto de trabajo segun tamanio, 1993 (pesos) ===\n")
print(t11[, c("tamanio", "empleo_pct", "va_por_puesto", "relativo", "salario_medio")], row.names = FALSE)
write.csv(t11[, c("tamanio", "empleo_pct", "va_por_puesto", "relativo", "salario_medio")], "resultados/tabla11_productividad_por_tamanio_1993.csv", row.names = FALSE)

t11$tamanio <- factor(t11$tamanio, levels = t11$tamanio)
f7 <- ggplot(t11, aes(tamanio, relativo)) +
  geom_col(fill = "#940028", width = 0.7) + geom_hline(yintercept = 1, linetype = "dashed") +
  labs(title = "Valor agregado por puesto de trabajo seg\u00fan tama\u00f1o del establecimiento, 1993",
       subtitle = "Promedio de la industria = 1. Quince divisiones industriales",
       x = "Ocupados por establecimiento", y = NULL,
       caption = "Fuente: elaboraci\u00f3n propia con datos del Censo Nacional Econ\u00f3mico 1994 (INDEC), cuadro 3.") +
  theme_minimal(base_size = 13) +
  theme(panel.grid.minor = element_blank(), panel.grid.major.x = element_blank(),
        axis.text.x = element_text(angle = 35, hjust = 1), plot.title = element_text(face = "bold", size = 13))
ggsave("resultados/fig7_productividad_por_tamanio_1993.png", f7, width = 8, height = 5, dpi = 300, bg = "white")
cat("\nListo. Tablas 10 y 11 y figura 7 guardadas en 'resultados'.\n")
