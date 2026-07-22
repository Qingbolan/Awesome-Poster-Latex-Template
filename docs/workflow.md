# Workflow

## From Existing PPTX

1. Render the PPTX to a reference PNG.
2. Extract `ppt/media/*` assets from the deck.
3. Preserve source-deck crops such as `srcRect` when deriving image assets.
4. Rebuild section chrome in LaTeX: page size, header, panel borders, section titles, and structural rules.
5. Convert text-heavy blocks into editable LaTeX.
6. Keep dense plots, logos, and screenshots as assets.
7. Render and compare against the reference at full size.

## From Paper To Poster

1. Identify the communication job: what a conference attendee should understand in under two minutes.
2. Allocate panels before writing text.
3. Use short claims, formulas, and visuals rather than paragraph-heavy prose.
4. Reserve the largest panel for evidence: experiments, benchmark results, system diagram, or task pipeline.
5. Use exact venue page size and inspect a full-resolution render.

## Validation

Run:

```bash
make check
```

This compiles the poster, renders it to PNG, and checks that the canvas size is correct and nonblank.
