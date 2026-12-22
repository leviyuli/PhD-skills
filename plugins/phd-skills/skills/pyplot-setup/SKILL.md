---
name: pyplot-setup
description: Create or revise scientific Python plots for publications and reports using compact physical dimensions, consistent typography, accessible colors, and publication export settings. Use for Matplotlib-based figures and notebook plots that should follow this plotting standard.
---

# Python publication plots

Make figures informative, simple, and legible at their final printed size. Apply these defaults when generating or revising Python plots; explicit instructions for the current task override them. Preserve the data and scientific meaning when restyling an existing figure.

## Core standard

All lengths below are in points unless specified otherwise. Frame sizes are **width × height** of the plotting area bounded by the axes, even when the top and right spines are hidden. The canvas is the full image: frame plus ticks, labels, colorbars, outside legends, any explicitly requested titles, and padding. Set the frame dimensions first and derive the larger canvas from rendered content. An inside legend uses existing frame space.

| Element | Default |
| --- | --- |
| All figure text | 7 pt, opaque black (`#000000`), including axis labels, ticks, legends and legend titles, annotations, panel letters, colorbar labels/ticks, and scientific-notation offsets |
| Small sample comparisons | Blue, red, then teal. Use stronger lines, lighter marker faces and pale area fills from the [color table](references/colors.md). |
| Font | Arial, falling back to DejaVu Sans when unavailable; keep mathematical text visually consistent |
| Axes and frames | 0.5 pt; show left and bottom spines only on Cartesian plots |
| Curves and mark outlines | 1 pt for major information; 0.5 pt for secondary information |
| Markers | 3 pt diameter; distinguish size from outline width |
| Major ticks | Outward, bottom and left only; length 3 pt, width 0.5 pt |
| Tick density | Aim for 4–5 major ticks and labels per axis; normally at most 6, fewer on small figures |
| Linear minor ticks | None |
| Base-10 log minor ticks | Unlabeled ticks at 2 and 5 within each decade; length 2 pt, width 0.5 pt |
| Background and grid | White; grid off |
| Legend | Frameless and compact; inside the axes, preferably upper right, without covering information; outside to the right only when no suitable inside position fits |

Use a **4 × 4 cm frame** by default, with **4.5 × 4 cm** as the wider default alternative (width × height). Normally keep individual frames within **6 × 5 cm**. All presets exclude surrounding content; check the full canvas against the manuscript row or column width before assuming two or three figures fit across A4. Dense x or y information can justify larger frame dimensions, such as **16 × 5 cm** for a full-row figure. Select frame dimensions for the information and final layout; do not shrink text to fit. Build at the intended final size rather than relying on later scaling in a document.

Add x and y axis labels only when needed to identify the quantities. Write quantity / unit, for example `j / A cm⁻²`, not `j (A/cm2)`. Use proper superscripts, upright unit symbols, and italic mathematical variables where appropriate. A Matplotlib math-text form is `r'$j$ / A cm$^{-2}$'`. Do not invent units for dimensionless quantities.

Keep captions and figure titles in notebook Markdown or other text outside the image; do not use axes titles or figure suptitles. Necessary scientific annotations, legends, and colorbar labels may remain in the figure at 7 pt. For script-only work, provide caption text separately from the exported image.

## Legend placement and size

Try the upper-right corner inside the axes first. Keep the entire legend, including handles and text, within the axes bounds with a small inset. If it overlaps curves, markers, error bars, uncertainty bands, or annotations, try another clear inside position. Inspect the rendered result; automatic best placement alone does not guarantee that all information remains visible.

Keep legend line samples and bar/patch handles proportional to the compact plot. Start with a handle length of about 1.5–2 times the 7 pt legend font size and modest handle-to-text and row spacing. Adjust handle length/height and padding to fit, while keeping markers, line styles, and color samples distinguishable. Preserve 7 pt text and meaningful labels rather than shrinking them to force a fit.

When no inside position fits without covering information, place the legend to the right of the frame and its surrounding labels and colorbars, normally aligned with the top of the axes, with a small gap clear of labels and colorbars. Preserve the frame dimensions; add the legend's measured width and gap to the right instead of shrinking the plot to make room. Follow the external-legend export procedure in [export and quality guidance](references/export-and-quality.md).

## Working guidance

1. Identify what the reader should compare and choose a frame preset and appropriate plot type. Retain meaningful scientific labels and annotations when revising plots.
2. Apply typography and artist settings, then inspect individual artists: styles alone may not cover existing annotations, colorbars, or libraries that reset defaults. For Matplotlib scatter plots, marker area is in pt² (`s=9` is the nominal counterpart of a 3 pt marker), while line-plot marker size is in pt.
3. Use the [color guidance](references/colors.md) for exact colors by mark, stepped gradients across ordered curves, grayscale comparisons, and data colormaps. Keep all text black even when it identifies a colored series.
4. Set tick locators for the scale. A locator's interval count is not its visible tick count; check the rendered ticks. Preserve meaningful category labels rather than silently discarding categories to reach a numeric tick target. Logarithmic major labels should retain meaningful powers of ten; thin them when needed. For other logarithm bases, choose minor positions appropriate to that base rather than applying decimal 2/5 positions blindly.
5. Define error bars and uncertainty in the notebook caption (for example SD, SEM, or a specified confidence interval), using only information supported by the data. Do not invent uncertainty, sample counts, or statistical results. Disclose filtering, normalization, smoothing, fitting, and other transformations outside the image; do not silently modify data to improve appearance.
6. Export and inspect using [export and quality guidance](references/export-and-quality.md). Read it before saving deliverables or reviewing publication readiness.

The supplied [ScientificColourMaps8 guide](ScientificColourMaps8/1README_ScientificColourMaps.pdf) and [license](ScientificColourMaps8/1LICENCE.pdf) accompany the original palette files. Keep their attribution intact. External references inform color and clarity decisions; this skill's explicit plotting defaults take precedence over differing publisher house styles.
