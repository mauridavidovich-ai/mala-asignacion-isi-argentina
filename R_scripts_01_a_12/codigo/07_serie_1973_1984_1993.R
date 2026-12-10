# =============================================================================
# Proyecto final Macro III (MAE UCEMA) - Mauricio Davidovich
# Paso 7: brechas DENTRO de cada division industrial, entre tamanios de
#         establecimiento, medidas igual en 1973, 1984 y 1993
# Datos (transcripciones propias de los censos, en datos/):
#   cne1974_division_tamanio.csv        CNE 1974, cuadros 2 c) y 3 e), datos de 1973
#   cne1985_cuadro6_division_tamanio.csv CNE 1985, cuadro 6, datos de 1984
#   cne1994_cuadro3_division_tamanio.csv CNE 1994, cuadro 3, datos de 1993
# En 1973 y 1984: 9 divisiones (CIIU Rev. 2) x 5 tamanios, toda la industria.
# En 1993: 15 de las 22 divisiones (CIIU Rev. 3), llevadas a 8 grupos, y los
#   tamanios cortan en 150 ocupados en vez de 100. Es una comparacion aproximada.
# Valor agregado: 1973 = valor agregado censal mas impuestos internos;
#   1984 = produccion menos materias primas, combustibles, energia y pagos a terceros;
#   1993 = valor agregado bruto.
# =============================================================================

library(ggplot2)
dir.create("resultados", showWarnings = FALSE)

# Participacion del salario de Estados Unidos por division de la CIIU Rev. 2
arch_nber <- "datos/nberces5818v1_s1987.csv"
if (!file.exists(arch_nber)) download.file("https://data.nber.org/nberces/nberces5818v1/nberces5818v1_s1987.csv", arch_nber, mode = "wb")
n <- read.csv(arch_nber); n <- n[n$year >= 1958 & n$year <= 1993, ]
rev2 <- c("20" = 31, "21" = 31, "22" = 32, "23" = 32, "31" = 32, "24" = 33, "25" = 33, "26" = 34, "27" = 34, "28" = 35,
          "29" = 35, "30" = 35, "32" = 36, "33" = 37, "34" = 38, "35" = 38, "36" = 38, "37" = 38, "38" = 38, "39" = 39)
n$g <- unname(rev2[as.character(n$sic %/% 100)])
us <- aggregate(cbind(pay, vadd) ~ g, data = n, FUN = sum)
beta <- setNames(1.5 * us$pay / us$vadd, us$g)
beta["3339"] <- 1.5 * sum(us$pay[us$g %in% c(33, 39)]) / sum(us$vadd[us$g %in% c(33, 39)])   # madera, muebles y otras

sigma <- 3; rho <- (sigma - 1) / sigma
medir <- function(d, etiqueta) {            # d: columnas g (grupo), cl (clase de tamanio), pers, va
  d <- aggregate(cbind(pers, va) ~ g + cl, data = d, FUN = sum)
  filas <- data.frame()
  for (gr in unique(d$g)) {
    x <- d[d$g == gr & d$pers > 0 & d$va > 0, ]; b <- beta[as.character(gr)]
    w <- x$va / sum(x$va); l <- x$pers / sum(x$pers); r <- log(w / l)
    desvio <- sqrt(sum(l * (r - sum(l * r))^2))
    lo <- (w / l^(b * rho))^(1 / (1 - b * rho)); lo <- lo / sum(lo)
    gan <- sum(w / l^(b * rho) * lo^(b * rho))^(1 / rho) - 1
    filas <- rbind(filas, data.frame(g = gr, desvio = desvio, gan = gan, va = sum(x$va), pers = sum(x$pers), b = b))
  }
  th <- filas$va / sum(filas$va); el <- filas$pers / sum(filas$pers)
  lo <- th * filas$b / sum(th * filas$b)
  tot <- aggregate(cbind(pers, va) ~ cl, data = d, FUN = sum)
  rel <- (tot$va / tot$pers) / (sum(tot$va) / sum(tot$pers))
  data.frame(censo = etiqueta, grupos = nrow(filas),
             desvio_dentro = round(sum(el * filas$desvio), 3),
             ganancia_dentro = round(100 * (exp(sum(th * log(1 + filas$gan))) - 1), 1),
             ganancia_entre = round(100 * (exp(sum(th * filas$b * log(lo / el))) - 1), 1),
             rel_hasta_5 = round(rel[tot$cl == 1], 2), rel_mayores = round(rel[tot$cl == 5], 2),
             empleo = round(sum(filas$pers)))
}

a <- read.csv("datos/cne1974_division_tamanio.csv")
d73  <- data.frame(g = a$division, cl = a$clase, pers = a$personal_total, va = a$valor_agregado_neto_impuestos_internos + a$impuestos_internos)
d73n <- transform(d73, va = a$valor_agregado_neto_impuestos_internos)
b <- read.csv("datos/cne1985_cuadro6_division_tamanio.csv"); b <- b[b$escala > 0, ]
d84 <- data.frame(g = b$division, cl = b$escala, pers = b$personal_total, va = b$valor_agregado_censal)
c3 <- read.csv("datos/cne1994_cuadro3_division_tamanio.csv")
c3 <- c3[c3$orden_tamanio >= 0 & c3$verificado == 1 & c3$division %in% c(15, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 32, 34, 36), ]
m3 <- c("15" = 31, "18" = 32, "19" = 32, "20" = 3339, "36" = 3339, "21" = 34, "22" = 34, "24" = 35, "25" = 35,
        "26" = 36, "27" = 37, "28" = 38, "29" = 38, "32" = 38, "34" = 38)
s <- c3$orden_tamanio
d93 <- data.frame(g = unname(m3[as.character(c3$division)]),
                  cl = ifelse(s <= 2, 1, ifelse(s == 3, 2, ifelse(s <= 6, 3, ifelse(s == 7, 4, 5)))),
                  pers = c3$puestos_total, va = c3$valor_agregado)
ocho <- function(d) { d$g[d$g %in% c(33, 39)] <- 3339; d }
sin  <- function(d) d[!d$g %in% c(31, 35), ]

tabla12 <- rbind(medir(d73, "1973"), medir(d84, "1984"), medir(d93, "1993 (aproximado)"))
cat("\n=== TABLA 12. Brechas dentro de las divisiones, entre tamanios de establecimiento ===\n")
print(tabla12, row.names = FALSE)
tabla13 <- rbind(medir(ocho(d73), "1973, 8 grupos"), medir(ocho(d84), "1984, 8 grupos"),
                 medir(d73n, "1973, neto de impuestos internos"),
                 medir(sin(d73), "1973, sin alimentos-tabaco ni quimica-petroleo"),
                 medir(sin(d84), "1984, sin alimentos-tabaco ni quimica-petroleo"))
cat("\n=== TABLA 13. Pruebas de robustez ===\n")
print(tabla13, row.names = FALSE)
write.csv(tabla12, "resultados/tabla12_serie_dentro_divisiones.csv", row.names = FALSE)
write.csv(tabla13, "resultados/tabla13_serie_robustez.csv", row.names = FALSE)

g <- rbind(data.frame(censo = tabla12$censo, medida = "Dentro de las divisiones, entre tama\u00f1os", valor = tabla12$ganancia_dentro),
           data.frame(censo = tabla12$censo, medida = "Entre divisiones", valor = tabla12$ganancia_entre))
f8 <- ggplot(g, aes(censo, valor, fill = medida)) +
  geom_col(position = position_dodge(width = 0.75), width = 0.7) +
  scale_fill_manual(values = c("Dentro de las divisiones, entre tama\u00f1os" = "#940028", "Entre divisiones" = "#A6A6A6")) +
  labs(title = "Ganancia potencial de reasignar el trabajo en la industria",
       subtitle = "Porcentaje del producto industrial, con el capital fijo",
       x = NULL, y = NULL,
       caption = "Fuente: elaboraci\u00f3n propia con datos de los censos econ\u00f3micos de 1974, 1985 y 1994 (INDEC).") +
  theme_minimal(base_size = 13) +
  theme(panel.grid.minor = element_blank(), panel.grid.major.x = element_blank(),
        legend.position = "bottom", legend.title = element_blank(), plot.title = element_text(face = "bold"))
ggsave("resultados/fig8_serie_dentro_divisiones.png", f8, width = 8, height = 5, dpi = 300, bg = "white")
cat("\nListo. Tablas 12 y 13 y figura 8 guardadas en 'resultados'.\n")
