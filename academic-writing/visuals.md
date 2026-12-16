# Publication tables and data figures

## Black-and-white three-rule tables

Use black text and exactly three horizontal rules on white. Use heavier top and bottom rules and a lighter rule below the full header. No vertical lines, cell borders, alternating shading, colored headers or heatmap fills. In Word clear all borders first and apply the three borders to the appropriate rows. In LaTeX adapt [the booktabs template](three-line.tex). For Markdown-only destinations provide the typeset source when exact rules matter.

Place units in headers, align numbers by decimal place or right edge, use consistent justified precision and define missing values. Use bold sparingly for a defined comparison. Explain intervals, sample sizes, abbreviations and ranking in notes where needed. Split wide tables by scientific question before shrinking type.

## Static scientific plots

Design a journal figure readable without interaction. Use the data directly. Deliver a rendered static image, preferably with a vector PDF or SVG and reproducible plotting source. Avoid HTML dashboards, KPI cards, rounded containers, shadows, gradients, decorative backgrounds, large headlines, toolbar captures and hover-only labels.

- Match the comparison. Use grouped bars with a zero baseline for a few categories, points with intervals for close estimates, lines for ordered sweeps, paired dots for matched changes, and distributions for variability. Use horizontal plots for long labels.
- Arrange related outcomes in tight aligned panels with small bold (a), (b) labels and a shared legend. Use common scales for the same quantity where appropriate. Separate unlike units. Use an inset only to reveal a scientifically relevant detail and mark its range.
- Use white space, thin dark axes, outward ticks, readable units and little or no grid. Use muted blue and orange for two groups, tonal families for ordered levels, and distinguish series by markers, line styles or hatching for grayscale. Keep the same mapping across figures.
- Label key values, effects or differences close to their marks when legible. Derive annotations from source values. Show error bars only with known meaning. Report the interval definition and independent sample count in the caption. Add significance letters or stars only for supported tests with defined comparisons and corrections.
- Start around 85 or 175 mm wide and 8–10 pt at final size, then follow the journal. Export vector text with embedded fonts where supported and a high-resolution PNG preview. Inspect at placement size and in grayscale for clipping, overlap, contrast, misleading scales and agreement with the source table.

## Reusable example

Run `python figure.py summary.csv figure` from this directory with Matplotlib installed. The CSV header is `group,method,estimate,low,high`. Supply one row per group and method, two methods and a common interval definition. Use `--ylabel "Throughput (jobs/step)"` for units and `--digits 3` for precision. First appearance controls order. This example is for nonnegative grouped estimates with intervals. For other designs adapt the plot to the evidence. Never fabricate interval endpoints to fit the template.
