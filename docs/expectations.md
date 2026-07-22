# Expectations

This project targets dense computer-science research posters, especially for top conferences where the audience expects technical substance and fast scanning.

## Appropriate Use Cases

- Algorithm, benchmark, systems, ML, database, NLP, security, networking, and HCI posters.
- Posters that need equations, algorithm summaries, experimental comparisons, tables, and institution logos.
- Rebuilding an existing PowerPoint poster into a maintainable LaTeX project.
- Creating a new poster from a paper, provided the paper content and figures are available.

## Non-Goals

- Fully automatic conversion of arbitrary PPTX files.
- Marketing-style hero pages or oversized visual storytelling layouts.
- Replacing author judgment about which results matter.
- Perfect visual matching to a PowerPoint source when the original has manually overlapped or low-resolution objects.

## Quality Bar

A usable output should:

- compile with a single `make check`;
- produce a nonblank full-size PNG render;
- keep all section titles readable and non-overlapping;
- keep text inside panel boundaries;
- make plots and tables readable from a normal poster-viewing distance;
- avoid rasterizing editable claims and equations unless source reconstruction would be more fragile than useful.

## Practical Boundary

For top-conference posters, it is usually correct to keep dense figures as images and rewrite explanatory text as LaTeX. That gives the right balance: robust layout, editable story, and faithful numerical plots.
