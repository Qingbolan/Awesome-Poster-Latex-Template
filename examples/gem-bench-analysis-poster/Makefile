TEX := src/main.tex
SHARED := ../../shared/poster-template-core.sty
SRC := $(wildcard src/*.tex) src/poster-template.sty $(SHARED)
OUT := build
PDF := $(OUT)/main.pdf
HUMAN_FIGURE_TEX := assets-src/human-evaluation-adllm.tex
HUMAN_FIGURE_SOURCE := assets/paper/human_evalution.pdf
HUMAN_FIGURE_PDF := $(OUT)/generated/human-evaluation-adllm.pdf
TEXINPUTS := src//:../../shared//:

.PHONY: all clean render-check typography-check check

all: $(PDF)

$(HUMAN_FIGURE_PDF): $(HUMAN_FIGURE_TEX) $(HUMAN_FIGURE_SOURCE)
	mkdir -p $(OUT)/generated
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=$(OUT)/generated $(HUMAN_FIGURE_TEX)

$(PDF): $(SRC) $(HUMAN_FIGURE_PDF)
	TEXINPUTS=$(TEXINPUTS) latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=$(OUT) $(TEX)

render-check: $(PDF)
	mkdir -p $(OUT)/rendered
	pdftoppm -png -singlefile -r 96 $(PDF) $(OUT)/rendered/main

typography-check:
	python3 scripts/check_typography.py

check: render-check typography-check
	python3 scripts/check_render.py

clean:
	TEXINPUTS=$(TEXINPUTS) latexmk -C -outdir=$(OUT) $(TEX)
	rm -rf $(OUT)
