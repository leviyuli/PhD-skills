# Color selection

Use color to convey relationships or distinguish samples. Reuse the same sample-to-color, marker, and line-style mapping across related figures, even when the plotting order changes. Avoid excessive colors; use shapes or line styles as a second cue when color alone is hard to distinguish at publication size.

## Choose by data meaning

| Data meaning | Starting choice from the supplied collection |
| --- | --- |
| Distinct, unordered samples | Categorical `batlowS` |
| Ordered values or magnitude | Sequential `batlow` |
| Deviations about a meaningful reference | Diverging `vik`, with the normalization centered at that reference |
| Periodic values such as phase | Cyclic `romaO`, with normalization covering the actual period |
| Grayscale sample comparison | Separated gray levels, supported by marker shapes or line styles |

These are starting choices, not mandatory palettes. Select alternatives from the supplied collection when they improve contrast or match the data. Do not use a diverging map without a meaningful center or a cyclic map for nonperiodic magnitude. Keep scales and normalization consistent when panels are intended for direct comparison. Do not use a rainbow map as the default.

## Load local palette tables

Resolve palette paths relative to the installed skill root, not the notebook's working directory. The bundle retains all 244 supplied text files: 62 normalized RGB tables (40 continuous maps and 22 categorical palettes), 160 discrete swatch tables, and 22 supplementary `_HEX.txt` listings. Load the normalized RGB tables directly with NumPy. Files under `DiscretePalettes/` and the `_HEX.txt` listings have two header lines followed by integer RGB values, swatch labels, and HEX codes; load their first three columns with `numpy.loadtxt(path, skiprows=2, usecols=(0, 1, 2)) / 255.0`, or parse the HEX column. Preserve the supplied row order. Do not apply the normalized-table loader to these swatch files. No separate palette package or network download is required.

- Sequential: [batlow.txt](../ScientificColourMaps8/batlow/batlow.txt).
- Categorical: [batlowS.txt](../ScientificColourMaps8/batlow/CategoricalPalettes/batlowS.txt). Use its supplied categorical ordering; do not sort by luminance or treat it as a continuous gradient. Select the first required entries, then assess their contrast at final size.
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
