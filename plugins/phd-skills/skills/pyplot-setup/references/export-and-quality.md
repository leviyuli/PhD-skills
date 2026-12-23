# Export and publication-size review

## Preserve physical dimensions

Treat the specified dimensions as the physical plotting frame, excluding ticks, labels, colorbars, outside legends, and padding. Convert centimeters to inches using `cm / 2.54`. Matplotlib's `figsize` specifies the full canvas, so setting it directly to the frame preset does not produce the requested frame size.

For margins in inches, compute `canvas_width = left + frame_width + right` and `canvas_height = bottom + frame_height + top`. Position the axes with `fig.add_axes([left / canvas_width, bottom / canvas_height, frame_width / canvas_width, frame_height / canvas_height])`. For multiple panels, specify each panel's frame size and account separately for gaps and shared decorations.

Draw the completed figure and measure all surrounding artists, including offset text and any explicitly requested titles. Grow margins to prevent clipping and overlap, then recompute the canvas size and normalized axes positions while preserving physical frame dimensions. Reserve separate space for colorbars so they do not steal frame width. Freeze or disable automatic layout for final placement: constrained layout and tight layout can change frame dimensions. If a fixed data aspect changes the active axes box, reconcile it with the requested frame size and verify the actual drawn frame.

Do not use `bbox_inches='tight'` for dimension-controlled exports: it changes the saved bounding box. Disable inherited `savefig.bbox='tight'` settings too. Save the complete calculated canvas. Resolve clipping by expanding margins while preserving the frame.

### Outside legend: preserve the frame size

Prefer an inside legend at the upper right, then another clear inside position. If none fits without covering information, place it to the right beyond labels and any colorbar, with a small gap. Measure the full legend and expand the canvas to include it with outer padding. Normally align it with the frame top. Wrap labels or use columns when helpful; increase canvas height if needed while preserving the frame and 7 pt text.

When resizing the canvas, remap axes and colorbar positions to preserve physical sizes and spacing. Reposition figure-coordinate artists as needed and redraw. Exclude the outside legend from automatic layout if necessary, but explicitly include its full bounds in the calculated canvas; layout exclusion alone does not prevent clipping.

Record the requested frame dimensions and resulting full canvas dimensions separately. After the final draw, verify each active frame using `ax.get_window_extent(renderer).transformed(fig.dpi_scale_trans.inverted())`; multiply its width and height in inches by 2.54 to compare with the requested centimeters within numerical tolerance. Place the export at its full physical size in the manuscript. If the full canvas exceeds a supplied publication limit, choose a smaller frame explicitly and regenerate at 7 pt rather than scaling down the export.

Notebook display scaling and automatic inline cropping are not evidence of the exported physical size. Inspect saved files independently of how the notebook displays them.

### Nyquist scale check

Check that overlaid traces remain distinguishable. For the preferred square frame, verify equal numeric spans. For both square and rectangular frames, compare the physical size per unit after the final draw using the active axes bounds, excluding margins and labels.

```python
from math import isclose

fig.canvas.draw()
box = ax.get_window_extent()
x0, x1 = ax.get_xlim()
y0, y1 = ax.get_ylim()
assert ax.get_xscale() == ax.get_yscale() == "linear"
assert y0 == 0 and y1 > 0 and x1 > x0
assert isclose(box.width / (x1 - x0), box.height / (y1 - y0), rel_tol=1e-9)
```

Preserve the aspect ratio in the document or slide. Verify equal distances for equal numeric increments and a zero y minimum in the placed figure. If the frame does not fit, adjust the layout or regenerate it at the intended dimensions. Never stretch one direction to fill the available space.

## Default deliverables

Export the same figure as **PDF**, **SVG**, and **600 dpi PNG** on a white background. These are defaults, subject to explicit task or submission requirements.

- Keep curves, axes, and text as vector elements where practical in PDF/SVG. For very dense scatter plots or meshes, selectively rasterize the dense artists at sufficient resolution while retaining vector text and axes.
- Prefer embedded TrueType fonts in PDF (`pdf.fonttype=42`) where the font supports embedding. SVG text (`svg.fonttype='none'`) remains editable but depends on fonts available to the reader; inspect font substitution. If portability requires outlined SVG text, make that choice explicit.
- Use the same layout and dimensions for every format. PNG pixel dimensions should match `cm / 2.54 × 600` within one pixel from rounding; PDF page dimensions should match `cm / 2.54 × 72` points. Check SVG physical dimensions or equivalent point dimensions as well. Use the calculated full canvas dimensions for these checks; verify frame dimensions separately from the final rendered axes bounds.
- By default, do not place a caption or title inside an export. If explicitly requested, reserve canvas space without reducing the frame. Keep caption text, error-bar definitions, transformation notes, and applicable palette attribution in the notebook or accompanying text.

## Inspect before delivery

Render or open the exported figure and review it at its intended publication size, not only enlarged on screen. Check:

- Correct frame and full canvas dimensions; no clipping at the canvas boundary or overlap among labels, tick text, legends, and colorbars. Surrounding content expands the canvas without reducing the frame.
- Compare similar panels side by side at final placement. Match axes dimensions, units, ranges, scale types and tick intervals. Make any necessary differences in scale easy to see.
- Numeric labels show at most two decimal places. Check for duplicate ticks, negative zero and misleading rounding. Confirm the underlying values retain their original precision.
- All text is 7 pt and opaque black (`#000000`), including offset notation, colorbar text, legend titles, and scientific annotations. Verify Arial or the stated fallback is actually used.
- Cartesian plots have outward bottom/left ticks and normally open top/right sides. Check dot and bar outlines separately from the axes. Prefer no outline or enclosing box. Any such edge is 0.5 pt black, even for highlighted marks and their legend handles.
- Tick counts are appropriate for the available space. Linear axes have no minor ticks; base-10 log axes have unlabeled 2/5 minor ticks per decade. Major tick length/width and log minor length/width follow the core standard.
- Units use the quantity / unit convention with proper exponents. No title or caption is embedded in the image unless explicitly requested.
- Key lines and bar fills use the intended [highlight colors](colors.md). Check that supporting shades stay visible without drawing attention away from the highlights. Verify consistent sample identities and a legible progression in grayscale.
- Inside legends fit wholly within the axes bounds, preferably at the upper right, and conceal no data, uncertainty, or annotations. Legend line samples and bar/patch handles are compact, distinguishable, and fully visible. Outside legends sit to the right, clear of labels and colorbars. Heatmap normalization represents the intended comparison and the colorbar remains readable.
- Error-bar meaning is explained outside the image, transformations are disclosed, and the plot still represents the source data faithfully.

Fix any observed issues and re-export affected files. If visual inspection cannot be performed in the current environment, state which checks were completed and that visual review remains outstanding; do not claim a visual pass.

## Representative review cases

| Case | What to verify |
| --- | --- |
| Small sample comparison, 4 × 4 cm or 4.5 × 4 cm frame | Compact tick count, readable 7 pt inside legend with compact handles and no overlap, consistent categorical mapping, 3 pt markers |
| Crowded plot requiring an outside legend | Legend clear to the right; unchanged frame dimensions; full canvas includes the measured legend bounds without clipping or scaling |
| Grayscale curves | Separated gray levels and redundant shapes/styles; secondary curves remain visible on white |
| Base-10 log plot | Meaningful major powers, unlabeled 2/5 minors in each decade, no accidental linear minor ticks on the other axis |
| Heatmap with colorbar | Appropriate palette/normalization, 7 pt colorbar labels and ticks, extra canvas space for the colorbar without reducing the frame |
| Dense wide plot, 16 × 5 cm frame | Justified width, unchanged 7 pt typography, controlled major tick density, exact frame dimensions and verified canvas size |

These cases guide review of generated plots; they do not require adding scripts or a demonstration notebook to this instructions-only skill.
