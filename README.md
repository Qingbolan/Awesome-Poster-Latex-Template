# Awesome Poster LaTeX Template

A practical LaTeX poster template system for computer-science top-conference posters.

This repository is built around one concrete use case: producing dense, polished research posters for venues such as KDD, SIGMOD, VLDB, NeurIPS, ICML, ICLR, ACL, OSDI, SOSP, NSDI, and related systems/data/AI conferences. The goal is not to provide decorative academic-poster themes. The goal is to make a poster maintainable when it contains algorithms, equations, tables, ablation plots, dataset comparisons, and institutional branding.

## What This Solves

- A1-style top-conference poster layout with constrained, predictable geometry.
- Reusable LaTeX primitives for poster panels, headers, absolute positioning, formula-heavy text blocks, arrows, legends, tables, and image assets.
- A reproducible reference project reconstructed from a real PowerPoint poster.
- A Codex skill for agents that need to create or adapt CS conference posters without drifting into landing-page or slide-deck design.

## What This Does Not Promise

- It is not a one-click PowerPoint-to-LaTeX converter.
- It does not automatically infer the best scientific story from a paper without human review.
- It does not make every figure editable. Dense plots and logos should usually remain as exported assets; claims, equations, section text, tables, and layout chrome should be editable.
- It does not replace venue-specific requirements. Always check the final page size, font size, and margin rules from the conference.

## Repository Layout

```text
.
├── templates/
│   └── topconf-poster/                 # reusable LaTeX poster project
├── examples/
│   └── im-matroid-ppt-reproduction/    # PPT-derived reproduction example
├── shared/
│   └── poster-template-core.sty         # shared layout primitive implementation
├── skills/
│   └── computer-science-poster-latex/  # Codex skill for this workflow
└── docs/
    ├── expectations.md
    └── workflow.md
```

## Quick Start

Build the reusable template:

```bash
cd templates/topconf-poster
make check
```

Build the reproduction example:

```bash
cd examples/im-matroid-ppt-reproduction
make check
```

The generated files are:

```text
build/main.pdf
build/rendered/main.png
```

## Recommended Workflow

1. Start from `templates/topconf-poster`.
2. Replace content macros in `src/content-original.tex` or split them into a new `src/content-<paper>.tex`.
3. Keep dense charts, screenshots, diagrams, and logos under `assets/`.
4. Use the shared layout primitives from `shared/poster-template-core.sty` through the project-local `src/poster-template.sty` wrapper instead of scattering ad hoc TikZ code.
5. Prefer `PosterAutoTextBlock` for editable prose-heavy blocks. It measures the rendered body, reduces font size within an explicit range when needed, and warns when content still exceeds the allocated panel.
6. Run `make check` after every meaningful layout change.
7. Inspect `build/rendered/main.png` at full size before exporting or submitting.

## Design Philosophy

Computer-science posters at top venues are working documents. Readers scan them under time pressure. The template prioritizes:

- fast visual parsing over decoration;
- stable section geometry over freeform canvas tweaks;
- content-aware fitting inside explicit panel bounds over opaque whole-poster auto-layout;
- editable research claims over rasterized text;
- enough density for serious technical content without turning the poster into a paper screenshot.

See [docs/expectations.md](docs/expectations.md) for the intended quality bar and limitations.
See [docs/block-interface-map.md](docs/block-interface-map.md) for the complete block API map and current migration status.

## Codex Skill

The bundled skill lives at:

```text
skills/computer-science-poster-latex
```

Use it when asking Codex to adapt this template for a new CS paper or to audit a poster against top-conference expectations.
