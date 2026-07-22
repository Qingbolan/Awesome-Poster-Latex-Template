# Poster Workflow Reference

## Layout Heuristics

- Use a small number of large sections. Dense CS posters usually work better with 4-6 panels than with many tiny boxes.
- Keep repeated panel styling stable: same border radius, title treatment, and internal margins.
- Use `PosterAutoTextBlock` for editable prose-heavy text that must stay inside a fixed panel. It gives local content-aware fitting without surrendering the poster's explicit section geometry.
- Use `PosterSectionStackPanel` and `PosterStackBlock` when horizontal dividers are semantic section boundaries rather than fixed decorative lines.
- Place formulas near the claim they support.
- Tables should be real LaTeX when small and central to the argument. Use image assets for large, already-published benchmark tables only when fidelity matters more than editability.
- Experimental plots should be grouped by comparison question, not by whatever order the files were exported.

## Common Failure Modes

- Rasterizing all text from a PPTX. This blocks content adaptation and often mismatches fonts.
- Rewriting all plots by hand. This wastes time and can introduce numerical errors.
- Letting section titles overlap images because content layers are drawn after chrome.
- Treating a poster like a landing page. Top-conference posters need scan density and technical evidence.
- Shrinking text to solve overcrowding. First reduce prose or rebalance panels.

## Suggested Panel Set For CS Posters

- Problem / Motivation
- Key Idea / Method
- Architecture / Algorithm
- Experiments / Benchmark
- Ablations / Analysis
- Takeaways / Deployment / Limitations

Choose the subset that fits the paper. Do not force every section into every poster.
