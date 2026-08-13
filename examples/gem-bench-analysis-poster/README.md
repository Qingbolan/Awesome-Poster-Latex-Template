# GEM-Bench KDD Poster

This project presents GEM-Bench as a conference benchmark poster optimized for
fast scanning in a crowded poster session. Its editorial hierarchy leads with
the shift from search results to generated answers, then moves through an
enlarged paper workflow, the paper's verbatim Zurich response pair, benchmark
coverage, and one consolidated evidence section for cross-judge and human
results.

The poster is authored as an A0 portrait page (`841 x 1189 mm`). Its logical
design canvas remains `2245 x 3179`, so all coordinates, images, rules, and the
three typography levels scale together.

Primary sources used:

- Local KDD LaTeX source: `/Users/macbook.silan.tech/Documents/GitHub/NG5001/GEM_Bench_KDD`
- Local repository: `/Users/macbook.silan.tech/Documents/GitHub/GEM-Bench`
- arXiv: `https://arxiv.org/abs/2509.14221`
- GitHub: `https://github.com/Generative-Engine-Marketing/GEM-Bench`

Layout reference:

- `../im-matroid-ppt-reproduction`

The page uses full-width visual bands and an asymmetric grid rather than equal
card panels. Dataset and result tables remain editable LaTeX using
booktabs-style rules. The paper's workflow, human/LLM preference figure, and
organization logos remain source-faithful visual assets. Avenir Next provides
the poster typography through XeLaTeX.

Build:

```bash
make check
```
