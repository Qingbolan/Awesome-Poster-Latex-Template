TEX := src/main.tex
SHARED := ../../shared/poster-template-core.sty
SRC := $(wildcard src/*.tex) src/poster-template.sty $(SHARED)
OUT := build
PDF := $(OUT)/main.pdf
MEDIA := $(wildcard assets/ppt-media/*) $(wildcard assets/ppt-derived/*)
TEXINPUTS := src//:../../shared//:

.PHONY: all clean render-check check

all: $(PDF)

$(PDF): $(SRC) $(MEDIA)
	TEXINPUTS=$(TEXINPUTS) latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=$(OUT) $(TEX)

render-check: $(PDF)
	mkdir -p $(OUT)/rendered
	pdftoppm -png -singlefile -r 96 $(PDF) $(OUT)/rendered/main

check: render-check
	python3 scripts/check_render.py

clean:
	TEXINPUTS=$(TEXINPUTS) latexmk -C -outdir=$(OUT) $(TEX)
	rm -rf $(OUT)
