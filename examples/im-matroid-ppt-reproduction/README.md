# IM-Matroid PPT Reproduction

This example reconstructs a PowerPoint research poster as a LaTeX project.

It demonstrates the intended balance for this repository:

- rebuild poster structure and section chrome in LaTeX;
- keep dense plots and logos as media assets;
- convert important explanatory text and equations into editable LaTeX blocks;
- preserve source-deck crops and image placement where useful.

## Source

The source deck is included at:

```text
assets/source/poster.pptx
```

Extracted media live under `assets/ppt-media/`. Derived crops live under `assets/ppt-derived/`.

## Build

```bash
make check
```

Outputs:

```text
build/main.pdf
build/rendered/main.png
```

## What To Learn From This Example

Use this example to inspect how a dense CS poster can be represented as maintainable LaTeX without pretending that every plot or logo should be redrawn. The project is a reference implementation, not a guarantee that arbitrary PPT files can be converted automatically.
