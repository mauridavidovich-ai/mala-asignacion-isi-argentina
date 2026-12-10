# =============================================================================
# Proyecto final Macro III (MAE UCEMA) - Mauricio Davidovich
# Paso 8: valor agregado por ocupado segun el tamanio del establecimiento,
#         para TODA la industria, en 1963, 1973, 1984 y 1993
# El censo de 1963 no cruza tamanio con rama: solo da el total de la industria
# por escala de ocupacion (y por jurisdiccion). Por eso aca la medida es la
# brecha entre tamanios en el conjunto de la industria, que mezcla diferencias
# entre ramas con diferencias dentro de cada rama. Para 1973, 1984 y 1993 se
# muestra al lado la medida dentro de las divisiones (paso 7) para comparar.
# Datos (transcripciones propias de los censos, en datos/):
#   cne1963_escala_ocupacion.csv   CNE 1963/64, cuadros 5 y 14 (personal al
#        30-IV-1964 y valor agregado de 1963), Capital, Gran Buenos Aires y resto
#   cne1963_cuadro1_total_pais.csv CNE 1963/64, cuadro 1 (clases A-B y C)
#   censos1935_1946_obreros_por_escala.csv  obreros por escala, 1935 y 1946
#   y los tres archivos del paso 7
# Avisos sobre 1963:
#   - Las escalas vienen con codigo (3 a 24) y la publicacion no trae la leyenda.
#     Los limites se infieren del promedio de ocupados por establecimiento de cada
#     codigo (1; 3,0; 7,4; 12,6; 19,5; 29,8; 41,7; 56,7; 71,9; 88,2; 120,7; ...),
#     que coincide con la escala del censo de 1974 hasta 50 ocupados.
#   - Los cuadros por escala cubren solo la clase C (96 % del personal). Las
#     clases A y B (1 o 2 personas, sin fuerza motriz) no tienen valor agregado.
#   - El cuadro de valor agregado tiene menos establecimientos que el de personal
#     (los que empezaron en 1964 no informaron 1963). El personal se ajusta por
#     la razon de establecimientos de cada escala; se muestra tambien sin ajustar.
# =============================================================================

library(ggplot2)
dir.create("resultados", showWarnings = FALSE)

# Participacion del salario de Estados Unidos en toda la industria (NBER-CES), x 1,5
arch_nber <- "datos/nberces5818v1_s1987.csv"
if (!file.exists(arch_nber)) download.file("https://data.nber.org/nberces/nberces5818v1/nberces5818v1_s1987.csv", arch_nber, mode = "wb")
n <- read.csv(arch_nber); n <- n[n$year >= 1958 & n$year <= 1993, ]
beta <- 1.5 * sum(n$pay, na.rm = TRUE) / sum(n$vadd, na.rm = TRUE)
sigma <- 3; rho <- (sigma - 1) / sigma
nombres <- c("Hasta 5", "6 a 10", "11 a 50", "51 a 100", "Mas de 100")

resumen <- function(x, etiqueta) {          # x: columnas cl (1 a 5), pers, va
  x <- aggregate(cbind(pers, va) ~ cl, data = x, FUN = sum); x <- x[order(x$cl), ]
  w <- x$va / sum(x$va); l <- x$pers / sum(x$pers); r <- log(w / l)
  lo <- (w / l^(beta * rho))^(1 / (1 - beta * rho)); lo <- lo / sum(lo)
  data.frame(censo = etiqueta, clase = nombres[x$cl], empleo_pct = round(100 * l, 1), valor_agregado_pct = round(100 * w, 1),
             va_por_ocupado_relativo = round(w / l, 2),
             desvio = round(sqrt(sum(l * (r - sum(l * r))^2)), 3),
             ganancia = round(100 * (sum(w / l^(beta * rho) * lo^(beta * rho))^(1 / rho) - 1), 1))
}

# --- 1963 ---
a <- read.csv("datos/cne1963_escala_ocupacion.csv"); a <- a[!is.na(a$clase), ]
a$pers_aj <- as.numeric(a$personal_total) * a$establecimientos_cuadro14 / a$establecimientos_cuadro5
d63  <- data.frame(cl = a$clase, pers = a$pers_aj, va = a$valor_agregado, region = a$region)
d63s <- transform(d63, pers = a$personal_total)
ab <- read.csv("datos/cne1963_cuadro1_total_pais.csv")
# Cota: sumar las clases A y B a "hasta 5" tomando TODO su valor de produccion como valor agregado
d63ab <- rbind(d63[, c("cl", "pers", "va")],
               data.frame(cl = 1, pers = ab$personal_ocupado[ab$tamanio == "A y B"], va = ab$valor_produccion[ab$tamanio == "A y B"]))

# --- 1973, 1984, 1993 (mismos archivos del paso 7) ---
b <- read.csv("datos/cne1974_division_tamanio.csv")
d73 <- data.frame(cl = b$clase, pers = b$personal_total, va = b$valor_agregado_neto_impuestos_internos + b$impuestos_internos)
d73n <- transform(d73, va = b$valor_agregado_neto_impuestos_internos)
e <- read.csv("datos/cne1985_cuadro6_division_tamanio.csv"); e <- e[e$escala > 0, ]
d84 <- data.frame(cl = e$escala, pers = e$personal_total, va = e$valor_agregado_censal)
c3 <- read.csv("datos/cne1994_cuadro3_division_tamanio.csv")
c3 <- c3[c3$orden_tamanio >= 0 & c3$verificado == 1 & c3$division %in% c(15, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 32, 34, 36), ]
s <- c3$orden_tamanio
d93 <- data.frame(cl = ifelse(s <= 2, 1, ifelse(s == 3, 2, ifelse(s <= 6, 3, ifelse(s == 7, 4, 5)))), pers = c3$puestos_total, va = c3$valor_agregado)

tabla14 <- rbind(resumen(d63, "1963"), resumen(d73, "1973"), resumen(d84, "1984"), resumen(d93, "1993 (aproximado)"))
cat("\n=== TABLA 14. Valor agregado por ocupado segun tamanio, toda la industria ===\n")
cat("(relativo = promedio de la industria igual a 1; desvio y ganancia son un numero por censo)\n")
print(tabla14, row.names = FALSE)

corto <- function(x, etiqueta) { r <- resumen(x, etiqueta); data.frame(caso = etiqueta, rel_hasta_5 = r$va_por_ocupado_relativo[1],
            rel_mayores = r$va_por_ocupado_relativo[5], desvio = r$desvio[1], ganancia = r$ganancia[1]) }
tabla15 <- rbind(corto(d63, "1963, base"),
                 corto(d63s, "1963, personal sin ajustar"),
                 corto(d63ab, "1963, con clases A y B (cota)"),
                 corto(rbind(d63s[, c("cl", "pers", "va")], d63ab[nrow(d63ab), ]), "1963, sin ajustar y con A y B (cota)"),
                 corto(d63[d63$region == "Capital Federal", ], "1963, Capital Federal"),
                 corto(d63[d63$region == "Partidos del Gran Buenos Aires", ], "1963, Gran Buenos Aires"),
                 corto(d63[d63$region == "Resto del pais", ], "1963, resto del pais"),
                 corto(d73, "1973, base"), corto(d73n, "1973, neto de impuestos internos"))
cat("\n=== TABLA 15. 1963: pruebas de robustez y regiones ===\n")
print(tabla15, row.names = FALSE)

# --- Cuanto del empleo esta en establecimientos de mas de 100 ocupados ---
o <- read.csv("datos/censos1935_1946_obreros_por_escala.csv")
grandes <- c("101 a 150", "151 a 200", "201 a 250", "251 a 500", "501 a 750", "751 a 1000", "Mas de 1000", "101 a 200", "201 a 300", "301 a 500", "501 a 1000")
p <- function(x) round(100 * sum(x$pers[x$cl == 5]) / sum(x$pers), 1)
tabla16 <- data.frame(censo = c("1935", "1946", "1963", "1973", "1984"),
                      unidad = c("obreros", "obreros", "personal, clase C", "personal", "personal"),
                      pct_en_mas_de_100 = c(round(100 * tapply(o$obreros[o$obreros_por_establecimiento %in% grandes], o$censo[o$obreros_por_establecimiento %in% grandes], sum) /
                                                    tapply(o$obreros, o$censo, sum), 1), p(d63s), p(d73), p(d84)))
cat("\n=== TABLA 16. Porcentaje del empleo industrial en establecimientos de mas de 100 ocupados ===\n")
print(tabla16, row.names = FALSE)

write.csv(tabla14, "resultados/tabla14_tamanio_toda_la_industria.csv", row.names = FALSE)
write.csv(tabla15, "resultados/tabla15_tamanio_1963_robustez.csv", row.names = FALSE)
write.csv(tabla16, "resultados/tabla16_empleo_en_grandes.csv", row.names = FALSE)

tabla14$clase <- factor(tabla14$clase, levels = nombres)
f9 <- ggplot(tabla14, aes(clase, va_por_ocupado_relativo, group = censo, colour = censo, linetype = censo)) +
  geom_hline(yintercept = 1, colour = "grey70") +
  geom_line(linewidth = 1) + geom_point(size = 2.5) +
  scale_x_discrete(labels = c("Hasta 5", "6 a 10", "11 a 50", "51 a 100", "M\u00e1s de 100")) +
  scale_colour_manual(values = c("1963" = "#940028", "1973" = "#000000", "1984" = "#7F7F7F", "1993 (aproximado)" = "#BFBFBF")) +
  scale_linetype_manual(values = c("1963" = "solid", "1973" = "solid", "1984" = "dashed", "1993 (aproximado)" = "dotted")) +
  labs(title = "Valor agregado por ocupado seg\u00fan el tama\u00f1o del establecimiento",
       subtitle = "Toda la industria manufacturera; promedio de cada censo = 1",
       x = "Ocupados por establecimiento", y = NULL,
       caption = "Fuente: elaboraci\u00f3n propia con datos de los censos econ\u00f3micos de 1963, 1974, 1985 y 1994 (INDEC).") +
  theme_minimal(base_size = 13) +
  theme(panel.grid.minor = element_blank(), legend.position = "bottom", legend.title = element_blank(),
        plot.title = element_text(face = "bold"))
ggsave("resultados/fig9_productividad_por_tamanio_1963_1993.png", f9, width = 8, height = 5, dpi = 300, bg = "white")
cat("\nListo. Tablas 14, 15 y 16 y figura 9 guardadas en 'resultados'.\n")
