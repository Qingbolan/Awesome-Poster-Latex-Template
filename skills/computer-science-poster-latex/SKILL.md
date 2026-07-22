---
name: computer-science-poster-latex
description: Build, adapt, audit, or repair LaTeX templates for dense computer-science top-conference posters, especially when working from papers, PPTX posters, research figures, equations, benchmark tables, algorithm summaries, or venue-size poster requirements.
---

# Computer Science Poster LaTeX

Use this skill to create or adapt a maintainable LaTeX poster project for CS research conferences.

## Start

1. Determine whether the user is working from an existing poster, a paper, or a blank topic.
2. Use the repository template at `templates/topconf-poster` when available.
3. Preserve the template's page model, panel geometry, and reusable macros unless the user explicitly asks for a different size or style.
4. Keep dense plots, screenshots, and logos as assets. Convert claims, equations, lists, tables, and section text into editable LaTeX when practical.
5. Run `make check` before delivery and inspect `build/rendered/main.png`.

## Poster Architecture

Use this ownership split:

- `src/main.tex`: page assembly, panel layout, asset placement.
- `src/content-*.tex`: paper-specific editable content macros.
- `src/poster-template.sty`: project-local compatibility wrapper.
- `shared/poster-template-core.sty`: shared dimensions, colors, typography, placement primitives, and content-aware text fitting.
- `assets/`: plots, diagrams, logos, source media, and crop-derived images.
- `scripts/check_render.py`: deterministic render sanity check.

Avoid scattering paper-specific prose directly across `main.tex`. Add or update named content macros instead.

For prose-heavy editable blocks, prefer `PosterAutoTextBlock` over raw `PosterAt` plus `minipage`. It preserves explicit panel ownership while measuring body height, reducing font size within a declared range, and warning on true overflow.

When horizontal dividers represent semantic section boundaries, use `PosterSectionStackPanel` plus `PosterStackBlock` instead of fixed `PosterLine` calls. The stack panel keeps explicit outer geometry while measuring child blocks, moving later sections down from the current cursor, and warning on panel overflow.

## From PPTX

When a source PPTX is available:

1. Treat the PPTX as the visual reference, not as a final architecture.
2. Extract media assets and preserve source-deck crop values if possible.
3. Rebuild section boxes, headings, key formulas, and explanatory text as LaTeX.
4. Keep dense experimental plots and institutional logos as images unless the user asks to redraw them.
5. Compare the rendered PNG against the source deck visually.

## From Paper

For a new paper poster:

1. Identify the audience outcome in one sentence.
2. Allocate panels before writing detailed text.
3. Use concise section names such as Problem, Method, System, Experiments, Results, and Takeaways only when they match the paper.
4. Put the strongest evidence in the largest panel.
5. Prefer short claims and labeled visuals over paragraph-heavy prose.

## Validation

Always run:

```bash
make check
```

If validation passes but the poster has visual issues, fix the layout and rerender. Do not deliver after compile-only validation when visual layout matters.

For more detail, read `references/poster-workflow.md`.
