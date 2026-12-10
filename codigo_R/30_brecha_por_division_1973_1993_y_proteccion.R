# 30. La brecha por tamaño dentro de cada división (CIIU Rev. 2) en 1973, 1984 y 1993, y la protección previa a la apertura de 1989-1991.
# Medida: pendiente del logaritmo del valor agregado por ocupado sobre el logaritmo del tamaño medio de la clase, ponderada por personal.
# Para 1993 hay dos variantes: solo las divisiones de la CIIU Rev. 3 con dato en todas sus clases ("completas") y todas las celdas con dato ("todas").
# Fuentes: CNE 1974, CNE 1985 y CNE 1994 (INDEC), transcriptos; protección de 1969 y aranceles de 1976-1977 por división, de la salida del script 21.
# Uso: Rscript 30_brecha_por_division_1973_1993_y_proteccion.R cne1974_division_tamanio.csv cne1985_cuadro6_division_tamanio.csv \
#        cne1994_cuadro3_division_tamanio.csv brecha_por_tamanio_por_division_1973_1984.csv carpeta_de_salida
args <- commandArgs(trailingOnly = TRUE); f74 <- args[1]; f85 <- args[2]; f94 <- args[3]; f21 <- args[4]; out <- args[5]
dir.create(out, showWarnings = FALSE, recursive = TRUE)
R3 <- c("15" = 31, "16" = 31, "17" = 32, "18" = 32, "19" = 32, "20" = 33, "36" = 33, "21" = 34, "22" = 34, "23" = 35, "24" = 35, "25" = 35, "26" = 36,
        "27" = 37, "28" = 38, "29" = 38, "30" = 38, "31" = 38, "32" = 38, "33" = 38, "34" = 38, "35" = 38)
NOM <- c("31" = "Alimentos, bebidas y tabaco", "32" = "Textiles, confecciones y cuero", "33" = "Madera y muebles", "34" = "Papel e imprenta",
         "35" = "Quimicos, petroleo y caucho", "36" = "Minerales no metalicos", "37" = "Metalicas basicas", "38" = "Productos metalicos, maquinaria y equipo", "39" = "Otras")

pend <- function(g) {
  g <- g[which(g$va > 0 & g$p > 0 & g$e > 0), ]
  if (nrow(g) < 3) return(NA_real_)
  x <- log(g$p / g$e); y <- log(g$va / g$p); w <- g$p / sum(g$p); mx <- sum(w * x); my <- sum(w * y)
  sum(w * (x - mx) * (y - my)) / sum(w * (x - mx)^2)
}
a <- read.csv(f74); a <- data.frame(d = a$division, k = a$clase, e = a$establecimientos, p = a$personal_total, va = a$valor_agregado_neto_impuestos_internos + a$impuestos_internos)
b <- read.csv(f85); b <- b[b$escala > 0, ]; b <- data.frame(d = b$division, k = b$escala, e = b$establecimientos, p = b$personal_total, va = b$valor_agregado_censal)
c0 <- read.csv(f94); c0 <- c0[c0$orden_tamanio >= 0, ]
c0$con <- !is.na(c0$valor_agregado) & !is.na(c0$puestos_total); c0$d <- unname(R3[as.character(c0$division)])
comp <- tapply(c0$con, c0$division, all); completas <- as.integer(names(comp)[comp])
cat("1993: celdas", nrow(c0), "| con dato", sum(c0$con), "| divisiones Rev. 3 completas:", length(completas), "de", length(comp), "\n")
junta <- function(x) {
  y <- aggregate(x[, c("locales", "puestos_total", "valor_agregado")], by = list(d = x$d, k = x$orden_tamanio), FUN = sum, na.rm = TRUE)
  names(y)[3:5] <- c("e", "p", "va"); y
}
c_todas <- junta(c0[c0$con, ]); c_comp <- junta(c0[c0$con & c0$division %in% completas, ])

Fd <- do.call(rbind, lapply(31:39, function(d) data.frame(division_ciiu_rev2 = d, nombre = NOM[as.character(d)],
  pendiente_1973 = pend(a[a$d == d, ]), pendiente_1984 = pend(b[b$d == d, ]),
  pendiente_1993_completas = pend(c_comp[c_comp$d == d, ]), pendiente_1993_todas = pend(c_todas[c_todas$d == d, ]),
  puestos_1993_completas = sum(c_comp$p[c_comp$d == d]), puestos_1993_todas = sum(c_todas$p[c_todas$d == d]))))
p21 <- read.csv(f21)[, c("division_ciiu_rev2", "prot69", "arancel_1976", "arancel_1977")]
Fd <- merge(Fd, p21, by = "division_ciiu_rev2", all.x = TRUE)
Fd$d_7384 <- Fd$pendiente_1984 - Fd$pendiente_1973
for (v in c("completas", "todas")) {
  Fd[[paste0("d_8493_", v)]] <- Fd[[paste0("pendiente_1993_", v)]] - Fd$pendiente_1984
  Fd[[paste0("dd_", v)]] <- Fd[[paste0("d_8493_", v)]] - Fd$d_7384
}
agr <- function(x) aggregate(x[, c("e", "p", "va")], by = list(k = x$k), FUN = sum, na.rm = TRUE)
tot <- data.frame(division_ciiu_rev2 = 0, nombre = "Toda la industria", pendiente_1973 = pend(agr(a)), pendiente_1984 = pend(agr(b)),
                  pendiente_1993_completas = pend(agr(c_comp)), pendiente_1993_todas = pend(agr(c_todas)),
                  puestos_1993_completas = sum(c_comp$p), puestos_1993_todas = sum(c_todas$p))
print(format(Fd, digits = 3)); print(format(tot, digits = 3))

# Correlación de rangos y valor p exacto por permutación (todas las permutaciones de las divisiones).
perms <- function(n) { if (n == 1) return(matrix(1L)); p <- perms(n - 1); do.call(rbind, lapply(1:n, function(i) cbind(i, p + (p >= i)))) }
sp <- function(x, y) {
  rx <- rank(x); ry <- rank(y); r0 <- cor(rx, ry); P <- perms(length(rx)); M <- matrix(rx[P], nrow(P))
  r <- as.vector((M - mean(rx)) %*% (ry - mean(ry))) / sqrt(sum((rx - mean(rx))^2) * sum((ry - mean(ry))^2))
  c(r0, mean(abs(r) >= abs(r0) - 1e-12))
}
vars <- c(d_7384 = "cambio de la pendiente 1973-1984", d_8493_completas = "cambio 1984-1993, divisiones completas", d_8493_todas = "cambio 1984-1993, todas las celdas",
          dd_completas = "cambio 1984-1993 menos cambio 1973-1984, divisiones completas", dd_todas = "cambio 1984-1993 menos cambio 1973-1984, todas las celdas")
expo <- c(prot69 = "proteccion nominal de 1969", arancel_1976 = "arancel legal de octubre de 1976", arancel_1977 = "arancel legal de diciembre de 1977")
Rc <- do.call(rbind, lapply(names(vars), function(y) do.call(rbind, lapply(names(expo), function(x) {
  g <- Fd[!is.na(Fd[[y]]) & !is.na(Fd[[x]]), ]; s <- sp(g[[x]], g[[y]])
  data.frame(variable = vars[[y]], exposicion = expo[[x]], divisiones = nrow(g), correlacion_de_rangos = s[1], p = s[2])
}))))
print(format(Rc, digits = 3))
num <- function(d) { d[] <- lapply(d, function(v) if (is.numeric(v)) round(v, 4) else v); d }
tot[setdiff(names(Fd), names(tot))] <- NA
write.csv(num(rbind(Fd, tot[, names(Fd)])), file.path(out, "brecha_por_division_1973_1984_1993.csv"), row.names = FALSE, na = "")
write.csv(num(Rc), file.path(out, "correlaciones_cambio_de_la_brecha_y_proteccion_previa.csv"), row.names = FALSE)
