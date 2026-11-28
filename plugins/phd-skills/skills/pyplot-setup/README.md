# pyplot-setup

An instructions-only skill for scientific Python plots in papers and reports: 7 pt typography, compact plot frames measured in centimeters, restrained line weights, accessible colors, and publication-size export checks.

## Contents

- [SKILL.md](SKILL.md): the plotting standard and workflow.
- [Color guidance](references/colors.md): palette selection and access to the supplied RGB tables.
- [Export and quality guidance](references/export-and-quality.md): PDF/SVG/600 dpi PNG output and final-size review.
- [ScientificColourMaps8 user guide](ScientificColourMaps8/1README_ScientificColourMaps.pdf) and [license](ScientificColourMaps8/1LICENCE.pdf): original documentation accompanying the Python-focused reference collection.

There is no Python package, helper API, or demonstration notebook. The agent writes or edits plotting code for each task using these instructions. Explicit task requirements can override the defaults.

## Usage

Point a skill-capable agent at this repository's `SKILL.md`, or install it and invoke:

```text
Use $pyplot-setup to plot these sample curves with a 4 × 4 cm frame.
Keep the caption in notebook Markdown and export PDF, SVG, and PNG.
```

Default frame sizes are **4 × 4 cm** and **4.5 × 4 cm** (width × height), using 4 × 4 cm when no size is specified. Size presets specify the area bounded by the axes. The full canvas adds room for ticks, labels, colorbars, outside legends, and any explicitly requested titles while preserving frame dimensions. Titles and captions stay outside the image by default.

It also supports restyling existing Python figures while preserving the data and scientific meaning.

## Manual installation

Copy `SKILL.md`, `references/`, and the bundled `ScientificColourMaps8/` directory into a skill folder named `pyplot-setup` under your agent's skill directory. For the Codex skill directory convention, use `$CODEX_HOME/skills/pyplot-setup` when `CODEX_HOME` is set, otherwise `~/.codex/skills/pyplot-setup`. Preserve the relative directory structure so local reference links and palette paths work. The source repository folder itself does not need renaming.

Installation and publishing are separate actions; creating this repository does neither. Using the skill's instructions requires no Python installation; generating Matplotlib plots requires an appropriate Python plotting environment.

## Palette bundle

The bundled collection contains every supplied text palette: 62 normalized RGB tables, 160 discrete swatch tables, and 22 supplementary HEX listings. Continuous, discrete, and categorical choices are preserved. The bundle contains 247 files totaling approximately **1.68 MB**, down from 2,154 files and 80.4 MB in the original multi-application distribution.

Preview images, diagnostic images, other software formats, bundled Python scripts, per-palette manuals, and duplicate license copies are omitted. The master guide preserves the source documentation and contributor credits; the retained license applies to all bundled palettes. The complete upstream distribution remains available through the source links in [color guidance](references/colors.md).

For a small fresh download, use the current GitHub branch ZIP or a shallow clone (`git clone --depth 1 https://github.com/leviyuli/pyplot_setup-skill.git`). A full Git clone also downloads history containing the original larger bundle. Copy only the skill files into the installation directory, excluding `.git`.

## Attribution

The supplied ScientificColourMaps8 collection is third-party material by Fabio Crameri and contributors. All 244 original palette text tables are retained unchanged, together with the original master user guide, license, and thank-you/attribution PDF. See [color guidance](references/colors.md) for source links and citation guidance. No additional license is imposed on that collection by this repository.
