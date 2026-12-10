# =============================================================================
# Proyecto final Macro III (MAE UCEMA) - Mauricio Davidovich
# Paso 1: datos, descomposicion del crecimiento de la productividad laboral
#         (McMillan y Rodrik, 2011) y dispersion de la productividad entre sectores
# Como correrlo: abrir este archivo en RStudio estando en la carpeta del proyecto
#                (la que contiene "codigo/") y apretar "Source".
# =============================================================================

# ---- 0. Paquetes y carpetas -------------------------------------------------
paquetes <- c("readxl", "ggplot2")
faltan <- paquetes[!paquetes %in% rownames(installed.packages())]
if (length(faltan) > 0) install.packages(faltan)
library(readxl)
library(ggplot2)

dir.create("datos", showWarnings = FALSE)
dir.create("resultados", showWarnings = FALSE)

# ---- 1. Descarga de los datos ----------------------------------------------
# GGDC 10-Sector Database (Timmer, de Vries y de Vries, 2015)
url_ggdc <- "https://www.rug.nl/ggdc/docs/10sd_jan15_2014.xlsx"
arch_ggdc <- "datos/ggdc10.xlsx"
if (!file.exists(arch_ggdc)) download.file(url_ggdc, arch_ggdc, mode = "wb")

# Maddison Project Database 2023 (Bolt y van Zanden, 2024)
url_mpd <- "https://dataverse.nl/api/access/datafile/421302"
arch_mpd <- "datos/mpd2023.xlsx"
if (!file.exists(arch_mpd)) download.file(url_mpd, arch_mpd, mode = "wb")

# ---- 2. Lectura y limpieza --------------------------------------------------
g <- as.data.frame(read_excel(arch_ggdc, sheet = "dataset", guess_max = 100000))
names(g) <- trimws(names(g))
sectores_orig <- names(g)[6:15]
sectores <- c("Agro", "Mineria", "Manufactura", "Electricidad_gas_agua", "Construccion",
              "Comercio", "Transporte", "Finanzas", "Gobierno", "Servicios_personales")
names(g)[6:15] <- sectores
for (s in sectores) g[[s]] <- suppressWarnings(as.numeric(g[[s]]))

# Devuelve dos matrices (anios x sectores): valor agregado a precios de 2005 y empleo
# "excluir" permite dejar afuera sectores (se usa para la prueba de robustez sin mineria)
datos_pais <- function(pais, excluir = character(0)) {
  sectores <- setdiff(sectores, excluir)
  va  <- g[g$Country == pais & g$Variable == "VA_Q05", c("Year", sectores)]
  emp <- g[g$Country == pais & g$Variable == "EMP",    c("Year", sectores)]
  va  <- va[complete.cases(va), ];  emp <- emp[complete.cases(emp), ]
  anios <- intersect(va$Year, emp$Year)
  va  <- va[match(anios, va$Year), ];  emp <- emp[match(anios, emp$Year), ]
  list(anios = anios,
       va  = as.matrix(va[, sectores]),
       emp = as.matrix(emp[, sectores]))
}

# ---- 3. Medidas -------------------------------------------------------------
# 3a. Dispersion de la productividad laboral entre sectores
#     s = participacion de cada sector en el valor agregado
#     l = participacion de cada sector en el empleo
#     Theil = suma de s * log(s / l). Vale 0 si todos los sectores tienen el mismo
#     producto por trabajador y crece con las brechas.
dispersion <- function(pais, excluir = character(0)) {
  d <- datos_pais(pais, excluir)
  s <- d$va / rowSums(d$va)
  l <- d$emp / rowSums(d$emp)
  rel <- s / l                                  # productividad relativa del sector
  theil <- rowSums(s * log(rel))
  media <- rowSums(l * log(rel))
  desvio <- sqrt(rowSums(l * (log(rel) - media)^2))
  data.frame(pais = pais, anio = d$anios, theil = theil, desvio_log = desvio)
}

# 3b. Descomposicion de McMillan y Rodrik (2011)
#     Cambio de la productividad agregada = "dentro de los sectores" + "cambio estructural"
#     dentro      = suma de l_inicial * cambio de la productividad del sector
#     estructural = suma de productividad_final * cambio de la participacion en el empleo
descomposicion <- function(pais, t0, t1, excluir = character(0)) {
  d <- datos_pais(pais, excluir)
  i0 <- match(t0, d$anios); i1 <- match(t1, d$anios)
  if (is.na(i0) | is.na(i1)) stop(paste("Faltan datos para", pais, t0, t1))
  p <- d$va / d$emp                              # productividad por sector
  l <- d$emp / rowSums(d$emp)
  P <- rowSums(d$va) / rowSums(d$emp)            # productividad agregada
  dentro      <- sum(l[i0, ] * (p[i1, ] - p[i0, ])) / P[i0]
  estructural <- sum(p[i1, ] * (l[i1, ] - l[i0, ])) / P[i0]
  total <- P[i1] / P[i0] - 1
  g_anual <- 100 * ((1 + total)^(1 / (t1 - t0)) - 1)
  data.frame(pais = pais, periodo = paste0(t0, "-", t1),
             crecimiento_anual = g_anual,
             dentro = g_anual * dentro / total,
             estructural = g_anual * estructural / total)
}

# ---- 4. Resultados ----------------------------------------------------------
# Tabla 1: descomposicion por periodo (puntos porcentuales por anio)
tabla1 <- rbind(
  descomposicion("ARG", 1950, 1974), descomposicion("ESP", 1950, 1974), descomposicion("ITA", 1951, 1974),
  descomposicion("ARG", 1974, 1990), descomposicion("ESP", 1974, 1990), descomposicion("ITA", 1974, 1990),
  descomposicion("ARG", 1990, 2011)
)
tabla1[, 3:5] <- round(tabla1[, 3:5], 2)
cat("\n=== TABLA 1. Crecimiento anual de la productividad laboral (%) y sus dos componentes ===\n")
print(tabla1, row.names = FALSE)
write.csv(tabla1, "resultados/tabla1_descomposicion.csv", row.names = FALSE)

# Tabla 2: dispersion entre sectores
disp <- rbind(dispersion("ARG"), dispersion("ESP"), dispersion("ITA"))
tabla2 <- disp[disp$anio %in% c(1950, 1951, 1960, 1974, 1990, 2000, 2009, 2011), ]
tabla2[, 3:4] <- round(tabla2[, 3:4], 3)
cat("\n=== TABLA 2. Dispersion de la productividad laboral entre sectores ===\n")
print(tabla2, row.names = FALSE)
write.csv(disp, "resultados/tabla2_dispersion.csv", row.names = FALSE)

# Tabla 2b (robustez): lo mismo sin mineria, que emplea al 0,5 % de los ocupados
disp_sm <- rbind(dispersion("ARG", "Mineria"), dispersion("ESP", "Mineria"), dispersion("ITA", "Mineria"))
tabla2b <- disp_sm[disp_sm$anio %in% c(1950, 1951, 1960, 1974, 1990, 2000, 2009, 2011), ]
tabla2b[, 3:4] <- round(tabla2b[, 3:4], 3)
cat("\n=== TABLA 2b. Dispersion entre sectores, sin mineria ===\n")
print(tabla2b, row.names = FALSE)
write.csv(disp_sm, "resultados/tabla2b_dispersion_sin_mineria.csv", row.names = FALSE)
tabla1b <- rbind(descomposicion("ARG", 1950, 1974, "Mineria"), descomposicion("ARG", 1974, 1990, "Mineria"),
                 descomposicion("ARG", 1990, 2011, "Mineria"))
tabla1b[, 3:5] <- round(tabla1b[, 3:5], 2)
cat("\n=== TABLA 1b. Descomposicion para Argentina, sin mineria ===\n")
print(tabla1b, row.names = FALSE)
write.csv(tabla1b, "resultados/tabla1b_descomposicion_sin_mineria.csv", row.names = FALSE)

# Tabla 3: Argentina, participacion en el empleo y productividad relativa por sector
d <- datos_pais("ARG")
l <- 100 * d$emp / rowSums(d$emp)
rel <- (d$va / rowSums(d$va)) / (d$emp / rowSums(d$emp))
filas <- match(c(1950, 1974, 1990, 2011), d$anios)
tabla3 <- data.frame(sector = sectores,
                     empleo_1950 = round(l[filas[1], ], 1), empleo_1974 = round(l[filas[2], ], 1),
                     empleo_1990 = round(l[filas[3], ], 1), empleo_2011 = round(l[filas[4], ], 1),
                     prod_rel_1950 = round(rel[filas[1], ], 2), prod_rel_1974 = round(rel[filas[2], ], 2),
                     prod_rel_1990 = round(rel[filas[3], ], 2), prod_rel_2011 = round(rel[filas[4], ], 2))
cat("\n=== TABLA 3. Argentina: empleo (% del total) y productividad relativa (promedio = 1) ===\n")
print(tabla3, row.names = FALSE)
write.csv(tabla3, "resultados/tabla3_argentina_sectores.csv", row.names = FALSE)

# ---- 5. Figuras -------------------------------------------------------------
nombres <- c(ARG = "Argentina", ESP = "Espa\u00f1a", ITA = "Italia")
colores <- c("Argentina" = "#940028", "Italia" = "#000000", "Espa\u00f1a" = "#A6A6A6")
tema <- theme_minimal(base_size = 13) +
  theme(panel.grid.minor = element_blank(), panel.grid.major.x = element_blank(),
        legend.position = "bottom", legend.title = element_blank(),
        plot.title = element_text(face = "bold"))

# Figura 1 (motivacion): PBI per capita, Maddison
m <- as.data.frame(read_excel(arch_mpd, sheet = "Full data", guess_max = 100000))
m <- m[m$countrycode %in% names(nombres) & m$year >= 1930 & m$year <= 2011, c("countrycode", "year", "gdppc")]
m$pais <- nombres[m$countrycode]
f1 <- ggplot(m, aes(year, gdppc, color = pais)) + geom_line(linewidth = 1.1) +
  scale_color_manual(values = colores) +
  labs(title = "PBI per c\u00e1pita, 1930-2011", x = NULL, y = "D\u00f3lares internacionales de 2011",
       caption = "Fuente: Maddison Project Database 2023.") + tema
ggsave("resultados/fig1_pbi_per_capita.png", f1, width = 8, height = 5, dpi = 300, bg = "white")

# Figura 2: dispersion de la productividad entre sectores
disp$pais_nombre <- nombres[disp$pais]
f2 <- ggplot(disp, aes(anio, theil, color = pais_nombre)) + geom_line(linewidth = 1.1) +
  scale_color_manual(values = colores) +
  labs(title = "Dispersi\u00f3n de la productividad laboral entre sectores",
       x = NULL, y = "\u00cdndice de Theil (0 = sin brechas)",
       caption = "Fuente: elaboraci\u00f3n propia con datos de la GGDC 10-Sector Database.") + tema
ggsave("resultados/fig2_dispersion.png", f2, width = 8, height = 5, dpi = 300, bg = "white")

# Figura A1 (apendice): la misma dispersion sin mineria
disp_sm$pais_nombre <- nombres[disp_sm$pais]
fa1 <- ggplot(disp_sm, aes(anio, theil, color = pais_nombre)) + geom_line(linewidth = 1.1) +
  scale_color_manual(values = colores) +
  labs(title = "Dispersi\u00f3n de la productividad laboral entre sectores, sin miner\u00eda",
       x = NULL, y = "\u00cdndice de Theil (0 = sin brechas)",
       caption = "Fuente: elaboraci\u00f3n propia con datos de la GGDC 10-Sector Database.") + tema
ggsave("resultados/figA1_dispersion_sin_mineria.png", fa1, width = 8, height = 5, dpi = 300, bg = "white")

# Figura 3: descomposicion del crecimiento de la productividad
t1 <- tabla1
t1$pais_nombre <- nombres[t1$pais]
largo <- rbind(data.frame(pais = t1$pais_nombre, periodo = t1$periodo, componente = "Dentro de los sectores", valor = t1$dentro),
               data.frame(pais = t1$pais_nombre, periodo = t1$periodo, componente = "Cambio estructural", valor = t1$estructural))
largo$grupo <- paste(largo$pais, largo$periodo, sep = "\n")
largo$grupo <- factor(largo$grupo, levels = unique(largo$grupo))
f3 <- ggplot(largo, aes(grupo, valor, fill = componente)) +
  geom_col(position = "stack", width = 0.7) + geom_hline(yintercept = 0) +
  scale_fill_manual(values = c("Dentro de los sectores" = "#A6A6A6", "Cambio estructural" = "#940028")) +
  labs(title = "Crecimiento anual de la productividad laboral y sus componentes",
       x = NULL, y = "Puntos porcentuales por a\u00f1o",
       caption = "Fuente: elaboraci\u00f3n propia con datos de la GGDC 10-Sector Database.") + tema +
  theme(axis.text.x = element_text(size = 9))
ggsave("resultados/fig3_descomposicion.png", f3, width = 9, height = 5, dpi = 300, bg = "white")

cat("\nListo. Tablas y figuras guardadas en la carpeta 'resultados'.\n")
