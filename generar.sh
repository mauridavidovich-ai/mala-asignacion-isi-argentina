#!/bin/sh
# Genera las tres salidas desde paper.md, para que queden iguales.
# Requiere pandoc y xelatex. Uso: sh generar.sh
set -e
pandoc paper.md -s -o paper_macro3.tex -H encabezado.tex
xelatex -interaction=nonstopmode -halt-on-error paper_macro3.tex >/dev/null
xelatex -interaction=nonstopmode -halt-on-error paper_macro3.tex >/dev/null
pandoc paper.md -o paper_macro3.docx --reference-doc=referencia.docx
rm -f paper_macro3.aux paper_macro3.log paper_macro3.out
echo "Listo: paper_macro3.tex, paper_macro3.pdf y paper_macro3.docx"
