# Color selection

Use color to convey relationships or distinguish samples. Reuse the same sample-to-color, marker, and line-style mapping across related figures, even when the plotting order changes. Avoid excessive colors; use shapes or line styles as a second cue when color alone is hard to distinguish at publication size.

## Highlight the key data

Use the solid colors below for important lines, bar faces and focal dots. Choose by scientific role. For example, if one treatment is the focus, use one highlight for that treatment throughout the figure. Give its uncertainty band a pale tint and keep the comparison curves quieter. Avoid assigning the three highlights automatically to the first three series.

| Highlight | Solid | Example gradient steps, light to dark | Pale fill |
| --- | --- | --- | --- |
| Rose | `#CD6171` | `#E6B0B8` → `#DC909C` → `#CD6171` | `#F8E7EA` |
| Teal | `#0195A1` | `#80CAD0` → `#4DB5BD` → `#0195A1` | `#D9EFF1` |
| Blue | `#2171B5` | `#90B8DA` → `#649CCB` → `#2171B5` | `#DEEAF4` |

Keep every text element black (`#000000`). Set `text.color`, `axes.labelcolor`, `xtick.labelcolor`, `ytick.labelcolor`, and `legend.labelcolor` to black before plotting. Check existing artists and annotations after styling. Place text on white or a pale background, moving it outside dark regions when needed.

## Dot and bar edges

Prefer no outline. If adjacent marks merge or a pale fill disappears on white, use a 0.5 pt black edge. Set these arguments independently of the data line width and the axes.

| Matplotlib artist | Frameless (preferred) | Optional black outline |
| --- | --- | --- |
| `ax.plot` with filled markers | `markeredgecolor="none", markeredgewidth=0` | `markeredgecolor="#000000", markeredgewidth=0.5` |
| `ax.scatter` with filled markers | `edgecolors="none", linewidths=0` | `edgecolors="#000000", linewidths=0.5` |
| `ax.bar` or `ax.barh` | `edgecolor="none", linewidth=0` | `edgecolor="#000000", linewidth=0.5` |

## Additional colors, in order of preference

1. **Gradients of the highlights.** Use lighter or darker steps of the same hue for related series. For ordered curves, sample one solid color per curve in sequence. For example, sample `LinearSegmentedColormap.from_list("cycles", ["#90B8DA", "#2171B5"])` at `np.linspace(0, 1, n)`. Make the order clear with a key or black endpoint labels. Avoid implying an order among unrelated categories.
2. **Grayscale.** If a gradient would mislead or adjacent steps are too similar, try distinct grays such as `#404040`, `#808080` and `#B0B0B0`. Pair them with different markers or line styles when needed.
3. **Fallback palette.** Only if those options still leave categories hard to distinguish, choose the fewest additional colors needed from the 15-color reference below. Check the chosen combination at final size and in grayscale.

| Color | Hex | Color | Hex |
| --- | --- | --- | --- |
| Black | `#000000` | Orange | `#F4A637` |
| Light blue | `#B6DBFF` | Vermilion | `#DB5829` |
| Mid blue | `#7BB0DF` | Maroon | `#894B45` |
| Dark blue | `#1964B0` | Light purple | `#D2BBD7` |
| Light teal | `#00C992` | Purple | `#AE75A2` |
| Teal | `#008A69` | Dark purple | `#882D71` |
| Dark teal | `#386350` | Gray | `#DEDEDE` |
| Yellow | `#E9DC6D` | | |

## Quantitative color scales

For continuous magnitude, use a sequential gradient. For deviations about a meaningful reference, center a diverging gradient there, for example blue through a pale neutral to rose. For periodic values, use a cyclic gradient spanning the actual period with matching endpoints. Keep scales and normalization consistent across comparable panels. Avoid rainbow defaults.

Use the bundled scientific maps below when the encoded quantity calls for a specialized gradient, such as a cyclic phase map, or when a specific map is requested. Keep the highlight and fallback rules above for categorical comparisons.

## Load local palette tables

Resolve palette paths relative to the installed skill root, not the notebook's working directory. The bundle retains all 244 supplied text files: 62 normalized RGB tables (40 continuous maps and 22 categorical palettes), 160 discrete swatch tables, and 22 supplementary `_HEX.txt` listings. Load the normalized RGB tables directly with NumPy. Files under `DiscretePalettes/` and the `_HEX.txt` listings have two header lines followed by integer RGB values, swatch labels, and HEX codes; load their first three columns with `numpy.loadtxt(path, skiprows=2, usecols=(0, 1, 2)) / 255.0`, or parse the HEX column. Preserve the supplied row order. Do not apply the normalized-table loader to these swatch files. No separate palette package or network download is required.

- Sequential: [batlow.txt](../ScientificColourMaps8/batlow/batlow.txt).
- If explicitly requested, use [batlowS.txt](../ScientificColourMaps8/batlow/CategoricalPalettes/batlowS.txt) in its supplied categorical order. Select the first required entries and assess their contrast at final size.
- Diverging: [vik.txt](../ScientificColourMaps8/vik/vik.txt).
- Cyclic: [romaO.txt](../ScientificColourMaps8/romaO/romaO.txt).
- Grayscale: [grayC.txt](../ScientificColourMaps8/grayC/grayC.txt). Choose a restricted range if the lightest colors disappear on white.

Construct a Matplotlib colormap from continuous RGB tables; use categorical RGB rows directly as sample colors. The slim bundle contains palette data rather than executable palette scripts. Choose visibly separated levels for grayscale sample comparisons; keep secondary curves visible at 0.5 pt. Inspect the final figure in grayscale when it must work without color. Accessible source palettes do not by themselves guarantee distinguishable overlapping curves or sufficient background contrast.

For continuous color encodings, provide a labeled colorbar when needed to interpret values. Apply the same 7 pt text and 0.5 pt frame/tick-width standard, and normally no more than six major labels. The Cartesian open-spine rule does not require removing a colorbar's outline.

## Sources and attribution

- [Fabio Crameri: Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) explains perceptual ordering, accessibility, and versioned citation. The bundled version is the reproducible local source; do not silently replace it with a newer download.
- [Scientific colour maps archive](https://doi.org/10.5281/zenodo.1243862): Crameri, F. (2018), *Scientific colour maps*, Zenodo. Retain the supplied version documentation and use its version-specific citation when recording provenance.
- [Bundled user guide](../ScientificColourMaps8/1README_ScientificColourMaps.pdf) and [license](../ScientificColourMaps8/1LICENCE.pdf): preserve these and the retained [thank-you/attribution PDF](../ScientificColourMaps8/1ThankYou.pdf) when copying or distributing the skill. The root license is the single retained copy of the 41 byte-identical licenses in the original collection; it covers all bundled palettes. The master guide retains contributor credits and source documentation. Read the license for the applicable reuse terms; do not apply a new repository license over these third-party assets.
- [Nature Reviews artwork guide](https://www.nature.com/documents/natrev-artworkguide.pdf) supports clarity, limited purposeful colors, and consistency. It chiefly addresses conceptual illustrations and includes an 8 pt house style; use the user's 7 pt standard here rather than importing all its publisher-specific rules.
