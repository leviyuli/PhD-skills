---
name: data-slides
description: Organize research measurements, plots and images into a PowerPoint data record with one or two summary pages followed by detailed figures. Use for concise comparisons, descriptive statistics of repeated measurements, selectable SVG plots and matching per-page Excel source files.
---

# Data Slides

Create an editable `.pptx` for collecting and comparing measurements. Use factual titles, sample IDs and recorded conditions. Omit covers, agendas, divider slides and conclusions. Keep interpretations, rankings, fits, smoothing, outlier removal and inferred values out of the slides and notes unless requested.

## Organize the deck into two sections

Use PowerPoint sections named **Summary** and **Detailed data**. Start with the first summary figure. If the editor lacks section support, identify each section in the page headings. Follow a user-specified structure when provided.

1. **Summary — one or two pages.** Choose the few measurements that best address the user's comparison. Start with one page. Use a second for a distinct question, condition or data group that needs its own space. A direct plot, a comparison on shared axes or a descriptive statistic can each stand alone. A simple editable illustration is optional when it clarifies a documented setup or concept. Avoid repeating the full collection here.
2. **Detailed data — all remaining pages.** Preserve the complete measurement record in the requested order, including runs represented in the summary. Show individual measurements, repeat scans and conditions without interpreting them. Keep the detailed plots, notes and source values intact when adding or revising a summary.

Plan the detailed panels first so the selection is traceable. Prefer the user's priorities, then measurements available under comparable conditions. Apply the same selection rule to every group, for example the first recorded sweep at a shared scan rate. In each summary panel's notes, identify the detailed panel IDs, selection rule, missing conditions and any exclusions. Never choose a run just because its value is extreme.

For repeated measurements, collect a parameter only when it helps comparison. Use a common measured quantity, unit and sampling rule. Keep different conditions separate and distinguish repeated scans from independent samples. Show individual points where legible. If useful, add a median, range or mean with a defined spread. Identify the statistic, units and count per group, and explain the calculation in notes. Show a lone observation as a point. Never count points along one trace as replicate experiments. Keep descriptive calculations in the summary.

## Map the material to pages

1. Inventory the supplied files, sample identifiers, quantities, units and conditions. **When a filename conflicts with a clear raw data header, use the header.** Check the instrument metadata and column headings for each run. Apply their labels, units and conditions to plots, slide text, notes and worksheet headers. Keep original filenames in the notes for traceability and flag discrepancies there. For example, if `LSV10mv.txt` records `Scan Rate(mV/s):20`, label the scan **20 mV/s**. Use filename details only for missing fields and flag ambiguous metadata. If a folder includes derived reports for the same runs, use the raw measurements once. Flag empty inputs.
2. Follow the requested page and panel order. Otherwise keep related measurements together. Number pages by their position in the finished deck, starting at 1. Assign each panel an identifier such as `P1a`, `P1b`, `P1c`, from left to right and then top to bottom. Include photos and illustrations in the lettering. For a single panel use `P1a` internally even if the visible letter is omitted.
3. Use each identifier as the PowerPoint object or group name, the key in that slide's speaker notes and, where plotting data exist, the worksheet name. Number continuously across sections. With two summary pages, the first detail page is `P3`. When pages move, update page labels, object names, notes, cross-references, worksheet names and workbook filenames together.

## Build each figure page

Use a copy of the [PowerPoint template](assets/template.pptx) unless the user provides another. Preserve its exact slide size of **6,480,175 × 6,119,813 EMU** (about **18 × 17 cm**, width × height), white background and upper-left title position. Replace the entire contents of the sample text boxes and remove unused boxes. Keep native slide text black and editable.

| Element | Default at final size |
| --- | --- |
| Short descriptive title | Arial 18 pt |
| Page annotations and lowercase panel letters **a**, **b**, **c** | Arial 10 pt. Use bold letters immediately above or beside the upper-left corner of each panel. |
| Text inside plots, including axes and legends | Arial 7 pt, following Pyplot Setup |

## Make comparisons easy at a glance

Plan [comparable plots](../pyplot-setup/SKILL.md#comparable-plots-on-one-page) together before drawing individual panels. Match their units, axis limits, tick positions, frame dimensions and series encodings, and align their baselines. For example, when LSV traces reach 4–6 A cm⁻², use **0–6.5 A cm⁻²** across the group. Allow whitespace around smaller traces. Use different limits only when the shared range obscures a trace or a necessary distinction. Keep the other axis shared when possible, make changed scales apparent and record exceptions in the notes.

Use **at most two decimal places** on numeric plot labels, including axes, legends and colorbars. Choose appropriate tick steps or rescale the displayed units consistently across the group. Keep the underlying data and Excel values at source precision.

Measure each complete plot canvas, including tick labels, colorbars and legends. For the bundled template, try two columns of 82 mm wide canvases, each 62 mm high for two rows or 42 mm high for three. Adapt the layout to the comparison. If crowded, rearrange the panels or continue on another page before shrinking text or stretching a plot.

Keep **each subfigure independently selectable and movable**. Put a plot on the slide as a single SVG picture. Keep the panel letter editable. When grouping related annotations, limit the group to one panel. Never flatten a page or combine multiple independent plots into one image. If an existing composite is the only source, separate it by faithful panel crops when possible. Flag inseparable content and request the original parts when needed.

In each slide's **speaker notes**, key the details by panel ID. Include applicable source filenames, sample names, test conditions, units, supplied captions, any necessary unit or sign conversion, and the workbook/sheet link in plain text, for example `P1b — EIS, 1.3 V, P1.xlsx / P1b`. Use only supplied conditions. Keep longer descriptions off the page.

## Prepare the panels

- **Raw measurements.** Apply [Pyplot Setup](../pyplot-setup/SKILL.md) and its [color rules](../pyplot-setup/references/colors.md). Preserve acquisition order. Export one self-contained vector SVG per plot at its intended physical size. Embed the SVG itself in the slide, uncropped and at its original aspect ratio. A compatibility preview may accompany the embedded vector. If the exporter uses an empty preview, supply a matching PNG from the same plot for older viewers. Keep intermediate figure files private unless asked for them.
- **Galvanostatic holds.** Put the [applied current density](../pyplot-setup/SKILL.md#galvanostatic-holds) in the editable subfigure heading or on the plot, for example `Galvanostatic hold · 4 A cm⁻²`. When setpoints differ, label each trace with its density in the legend or beside the curve. Keep the setpoint visible without opening the notes.
- **EIS Nyquist plots.** Overlay compatible spectra in one [Nyquist plot](../pyplot-setup/SKILL.md#eis-nyquist-plots) with distinguishable markers and a compact key. Keep all traces in that panel's SVG and worksheet. Split crowded overlays into comparable groups. Prefer **square axes** by choosing equal numeric spans. Always start `−Z″` at zero and preserve equal physical length per unit on both axes. The x minimum may differ from zero. Keep off-scale measurements in Excel and identify them in notes.
- **Supplied artwork.** Apply [Joule PDF's panel review](../joule-pdf/SKILL.md#review-figures) to plots, diagrams, photographs and mixed figures. Preserve original colors, annotations, scale bars, proportions and meaning. Flag conflicts in supplied figures. Redraw only when requested and supported by source data. Use only the figure checks from the PDF workflow.
- **New illustrations.** Use an illustration on a summary page when it explains the comparison. Include new drawings in Detailed data only on explicit request. Follow [Schematic Skill](../schematic-skill/SKILL.md) for scientific fidelity, colors and line weights. Build editable vector parts directly on the slide, grouped by illustration, or embed an editable SVG that can be converted to shapes in the target editor. Keep text and components accessible for editing. No separate illustration file is needed.

## Include the plotted data

When raw data are supplied, deliver **one plain Excel workbook per page containing plots from those data**. Use the same arrays for the SVG and the workbook. Save one worksheet per plotted panel, including all of its series. Skip image-only panels without renumbering the others. Never invent numbers or digitize screenshots to fill missing sheets.

For example, a page with LSV, Nyquist and galvanostatic measurements produces `P1.xlsx` with sheets `P1a`, `P1b` and `P1c`. If page 2 starts with a micrograph and then a measured plot, `P2.xlsx` starts with `P2b`.

- Put plain column headers with sample IDs, quantities and units in row 1. Store numeric observations at source precision from row 2. Share an x column only for identical x values in the same order. Otherwise keep a separate x/y pair per series. Preserve missing values as blanks, unequal lengths, duplicates and sweep reversals.
- Include the exact displayed coordinates. For Nyquist data retain frequency when supplied and label the plotted imaginary component `−Z″`. If a supplied column was converted, retain its original values in a clearly labeled column alongside the plotted ones.
- Give each summary plot its own sheet even if the measurements appear again in Detailed data. For a collected parameter include the contributing run IDs, measured inputs, matching detail panel IDs, and any plotted statistic, spread and sample count in plain columns. Retain the full traces in the detail workbooks.
- Keep Excel defaults throughout. Add no custom fonts, fills, borders, number formats, column styling, merged cells, tables, charts, formulas or summary sheets. Use the [source data helper](scripts/source_data.mjs) when convenient. It accepts the plotting arrays as described in its header.

## Verify the saved files

Check the saved section names, membership and order. Confirm one or two summary pages precede the detailed record. Trace each summary series to its detailed source, recompute any statistics from those observations and verify that no individual runs were lost.

Render each page at its intended size. Compare similar panels side by side and check matched scales, distinct tick labels, readable overlays and any range exceptions. Verify Nyquist geometry after placement. Check clipping, alignment and panel letters. Reopen the deck and confirm the page size, editable notes and separate panel objects. In the saved PPTX, trace each generated plot's picture relationship (often `asvg:svgBlip`) to its own embedded SVG. Check that the placed width and height match the complete SVG canvas.

Reopen each workbook and match sheet order, headers, point counts, units, signs, missing entries and values against the plotting arrays and panel IDs. Deliver the PowerPoint and applicable `P1.xlsx`, `P2.xlsx`, … files together. Identify any unavailable source data or unverified editing features briefly.
