# Top-Conference Poster Template

This is a reusable LaTeX project for dense computer-science conference posters.

The template currently ships with the IM-matroid source-case content so the project is immediately buildable and visually inspectable. For a new poster, replace the macros in `src/content-original.tex` or create a new `src/content-<paper>.tex` and update `src/main.tex` to import it.

## Build

```bash
make check
```

Outputs:

```text
build/main.pdf
build/rendered/main.png
```

## Editing Model

- `src/main.tex`: page assembly, panel placement, asset placement.
- `src/content-original.tex`: editable content blocks for the source case.
- `src/poster-template.sty`: compatibility wrapper for the shared layout primitives.
- `../../shared/poster-template-core.sty`: reusable dimensions, colors, typography, placement primitives, and content-aware text fitting.
- `assets/ppt-media/`: source-case media assets.
- `assets/ppt-derived/`: crop-normalized source-case assets.

For a new paper, keep the layout primitives stable and replace content in named macros. Dense figures can remain images; explanatory claims, formulas, and tables should be LaTeX when practical.

Use `PosterAutoTextBlock` for editable text that must stay within a fixed panel. The environment keeps the coordinate-based poster architecture predictable while measuring the body and shrinking from a maximum font size down to a declared minimum before emitting an overflow warning.

## Page Size

The template uses a `2245 x 3179` px coordinate system at 96 px/in, corresponding to A1 portrait output.
