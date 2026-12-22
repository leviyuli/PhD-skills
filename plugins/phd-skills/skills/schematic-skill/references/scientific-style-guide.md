# Scientific Schematic Style Guide

Use minimalist 2D technical line art. Draw a recognizable silhouette on white, separate parts with flat grays, and put the accent where the interaction happens. The [articulated arm](articulated-arm.svg) shows the intended line weight and spacing. Honor requested variations in geometry and mark colors while preserving the scope selected in `SKILL.md`, scientific fidelity and editability.

## Contents

- Visual tokens
- Composition and density
- Geometry and dimensionality
- Labels and typography
- Lines and semantic encoding
- Scientific primitives
- Layout archetypes
- Data boundary and anti-patterns
- SVG construction
- Preflight checklist

## Visual Tokens

### Palette

| Role | Value | Use |
|---|---|---|
| Canvas | `#FFFFFF` | White background and open space |
| Text | `#000000` | All visible type, at full opacity |
| Outline | `#252A2E` | Object contours, joints and neutral arrowheads |
| Secondary line | `#626D73` | Leaders and passive paths |
| Reference line | `#B8C0C5` | Ground lines, guides and dashed reference geometry |
| Neutral fills | `#D9DFE4`, `#ADB8C2` | Light bodies and darker adjoining parts |

Use one accent, normally blue, for the focal mechanism or coherent path. For requested categories, use as many rows as needed in the order below. Keep each identity consistent across panels, legends, and related plots. Use shape, hatching or line style to distinguish materials and phases before adding hues.

| Accent | Line or outline | Dot or marker face | Large area or band |
| --- | --- | --- | --- |
| Blue | `#3498DB` | `#7CB7DD` | `#E1F0FA` |
| Red | `#FF3B30` | `#F87569` | `#FDE6E3` |
| Teal | `#58BDB7` | `#9AD4D0` | `#E0F3F2` |

Use the stronger stroke to define an active edge or trace. Give small dots a thin dark rim where needed. Keep broad regions, fluids and requested workflow blocks pale and flat. Tint the shape itself so nearby lines and text stay opaque. In the template, combine a hue and a mark in one class, such as `blue-line`, `red-dot` or `teal-fill`.

For an ordered family of conceptual lines, step the color **between** lines. Give each path one solid stroke. A blue series can progress from `#7CB7DD` through `#3498DB` to charcoal `#404040`. A second hue or a light-to-dark grayscale sequence can also convey order. Keep the progression legible through spacing, line style or geometry. Avoid decorative gradients within objects.

Every distinction must remain intelligible in grayscale. Never use color as the sole carrier of identity, state, direction, or hazard.

### Typography (when text is needed)

- Default to no visible text. These sizes apply to essential or explicitly requested labels.
- Always use opaque black (`#000000`) for labels, secondary notes, symbols, subscripts, legends, panel letters and headings. Use weight and placement for hierarchy. Place text on white or a pale fill, moving it outside dark geometry if needed.
- Font stack: `Arial, Helvetica, sans-serif`; do not load web fonts.
- Default label: 24 units, weight 400 or 500.
- Emphasized component or panel heading: 28-32 units, weight 600.
- Panel letter: 32-36 units, weight 700.
- Secondary annotation: 20-22 units; never smaller in the 1600-unit journal-wide preset.
- Keep visible figure titles out of the graphic unless requested. Always retain the accessible SVG `<title>` and `<desc>`.
- Keep labels horizontal and concise. Use two lines only when one line would create a collision or excessive leader length.
- Format subscripts and superscripts with `<tspan baseline-shift="sub|super" font-size="70%">` so text stays editable.

### Stroke and Spacing

- Base stroke: 2.5 units; secondary leader: 2 units; focal path: 3 units.
- For a compact standalone drawing, crop the viewBox around the subject with breathing room. Check that fine lines and joints remain distinct at the intended size.
- Use round line joins and caps for paths; apparatus boundaries may use square caps when physically meaningful.
- Default outer margin: 64 units.
- Panel gap when a panel layout is requested: 32-48 units.
- Align major geometry and labels to an 8-unit grid when practical.
- Keep at least 16 units between a label and unrelated geometry, and at least 24 units between neighboring labels.
- Use restrained corner radii of 4-8 units only for abstract process blocks; physical components should reflect their actual simplified shape.

## Composition and Density

- Select one drawable relationship, interaction, structure, or change from the supplied context. Formulate a simple visual framing for an initial idea, identifying consequential interpretations in the accompanying note.
- Default to one sparse illustration with no visible labels or arrows. Let proximity, contact, nesting, shape, and state differences express the relationship.
- Keep only forms needed for that relationship. Narrow an overloaded concept while preserving explicitly required content; ask when requirements cannot be resolved faithfully.
- Keep one focal element or coherent active region. Apply a reading direction only when sequence or direction belongs to the idea.
- Leave generous negative space around apparatus silhouettes and material interfaces. Do not fill empty areas with icons, textures, or captions.
- Use a minimal matched comparison when the chosen idea needs a state difference, keeping unchanged geometry fixed. Create panel grids, figure series, and overview/detail layouts only when requested.
- Add panel letters or headings only when requested or necessary to reference a requested panel layout.

## Geometry and Dimensionality

### Default 2D

Use side views, cross-sections, aligned states, and layer stacks. Build the silhouette from simple paths, circles and polygons. Preserve telling details such as a white pivot, a contact gap or a material boundary. Use a faint baseline or a dashed alternate position only if it clarifies the relationship. Simplify screws, housings, wiring, tubing bends, atomic detail, and background context unless they change function or interpretation.

### Permitted Light 3D

Use flat axonometric geometry only for an assembly, exploded stack, vessel arrangement, spatial path, or other depth-dependent relationship.

- Use parallel 30-degree depth edges with no vanishing point.
- Show no more than three visible depth planes or exploded layers at once.
- Use flat grayscale facet values; do not simulate a light source.
- Use transparency only for fluids, beams, or an enclosing volume whose interior must remain visible.
- Do not add drop shadows, glow, bevels, perspective distortion, or decorative gradients.
- Choose a section or cutaway when internal function is the focus. Add separate overview/detail views when requested.

## Labels and Leaders

Keep labels out of the drawing unless essential or requested. Keep longer explanations and consequential assumptions in the accompanying note. When labels are needed:

- Put short labels inside simple, spacious layers or blocks.
- Put necessary labels outside the object when interior space is limited.
- Route leader lines from label to object without arrowheads unless direction is meaningful.
- Leaders must not cross one another, pass through text, or be confused with flow arrows.
- End leaders at a boundary or small anchor dot; do not let them float ambiguously within a component.
- Prefer short direct labels. Use a legend only when the requested content needs a key.

## Lines and Semantic Encoding

Start without arrows or connectors. Add a directional mark only when the relationship would otherwise be ambiguous or the user requests it. Use the following vocabulary for marks that remain after the deletion pass.

| Primitive | Meaning |
|---|---|
| Solid dark arrow | Primary physical or causal direction |
| Solid accent arrow | Focal active path or mechanism, with the head matching the stroke |
| Thin gray arrow | Secondary or contextual direction |
| Dashed line or arrow | Boundary, hidden structure, passive/optional path, or reference level |
| Wavy line | Radiation, excitation, or emitted light |
| Double-headed arrow | Reversible exchange or explicitly bidirectional motion |
| Leader without arrowhead | Component identification only |
| Dotted frame | Zoom source or conceptual grouping |

- Use orthogonal connectors for workflow and system relationships.
- Straight, diagonal, curved, or wavy arrows are permitted for physical direction, force vectors, particle motion, light paths, electron transfer, diffusion, and reaction pathways.
- Distinguish necessary flow families by geometry, with labels only when needed. For example, use a tube-like path for fluid, a wavy path for light, and a thin directed line for electrons.
- Avoid connector crossings. If a physical crossing is unavoidable, add a small bridge or visibly separate the paths.
- When an arrow needs a label, place it beside a clear path segment with adequate whitespace; never print text on top of a line.

## Scientific Primitives

### Matter and Interfaces

- Atoms and ions: simple circles with consistent size; include charge only when relevant.
- Molecules: minimal ball-and-stick or labeled glyphs; do not invent geometry.
- Solids and membranes: flat layers, using distinct hatching when necessary; label only when identity cannot be conveyed otherwise.
- Porous media: sparse repeated voids or particles, not stochastic photorealistic texture.
- Fluids: pale fill bounded by the containing vessel; use a simple horizontal or gently curved surface.
- Interfaces: a clear shared boundary; emphasize only the active region.

### Apparatus

- Vessels and cells: simplified cross-section or silhouette showing functional chambers, ports, and interfaces.
- Electrodes and membranes: narrow layers with consistent orientation; add labels when necessary.
- Tubing and flow: clean paths; add inlet/outlet labels or directional arrows only when the chosen idea needs them.
- Optical systems: source, beam path, lens/mirror/splitter, sample, and detector; preserve the actual path order.
- Characterization devices: show the functional signal chain before external housings.
- Electrical paths: thin solid lines; show polarity or terminal identity only when supplied or scientifically necessary.

### Insets and Profiles

- A zoom inset needs a source frame, a destination frame, and one or two clear leaders.
- A qualitative profile needs only the curve, named states or regions, and direction. Omit numeric ticks and measured-looking noise.
- Identify plot-like elements as conceptual in the image or an applicable accompanying note when readers could mistake them for data.

## Layout Archetypes

### Concept

Use a minimal spatial arrangement, contact, nesting, layers, or a matched state difference to make the selected idea visible. A simple physical analogy can help develop an abstract idea; identify the analogy in the accompanying note and avoid implying an unsupported mechanism.

### Mechanism

Prefer a focused interaction or interface cross-section. Use matched states when change is essential, keeping unchanged geometry fixed. Highlight only the active region. Include only supported directionality and the marks needed to understand it.

### Experimental Setup

Show the simplified apparatus or local interface needed for the selected principle. Preserve required components and their physical order. Use a cross-section or exploded view when assembly matters. Do not add conventional components that the user did not specify.

### Characterization Device

Show only the supplied components required to explain the selected measurement principle, preserving their signal order. Include a complete signal chain only when needed or requested. Output graphics remain symbolic and contain no fabricated results.

### Workflow or System

Select the essential transformation or dependency from the wider system. Use spacing and arrangement before adding connectors. Draw a complete workflow or network when requested, preserving its required order and relationships.

## Data Boundary and Anti-Patterns

Do not produce:

- measured-looking spectra, time series, scatter plots, maps, microscopy images, reconstructions, or statistical panels;
- numeric axes, scale bars, error bars, p-values, confidence intervals, or fitted parameters unless directly supplied and explicitly requested outside this skill's default scope;
- dark technical themes, neon accents, glossy 3D, stock icons, clip-art laboratories, or arbitrary molecule decoration;
- dense legends, paragraph-length labels, connector tangles, tiny text, or repeated boxes with no hierarchy;
- causal arrows, reaction products, materials, operating conditions, or relative dimensions inferred solely to make the figure look complete.

## SVG Construction

- Start from the existing template. Keep `<title>` first and `<desc>` second, replace their placeholders, use unique IDs, and connect them through `aria-labelledby` with `role="img"`. This accessibility text remains required in drawings without visible labels.
- Keep vector geometry, inline styles, and local fragment references self-contained. Add no HTML wrapper, raster `<image>`, scripts, external fonts, stylesheets, network URLs, or data URLs. Remove unused definitions and instructional comments from the final SVG.
- Keep visible text editable as `<text>`, using `<tspan>` for scientific notation. Keep text outside translucent groups. Check the rendered fill of every text style, including nested spans. Version existing output filenames unless replacement was requested.
- Run `scripts/validate_svg.py <output.svg>` with Python 3. Inspect the actual render at full and approximately half size for overlaps, clipping, ambiguous contacts, and grayscale readability. Correct defects before delivery.

## Preflight Checklist

- [ ] The schematic expresses one selected idea; every form and mark survives the deletion pass.
- [ ] Every scientific entity, ordering, and arrow is supported by the brief.
- [ ] Explicitly required content and requested image counts are preserved.
- [ ] No actual-looking data or invented quantitative detail appears.
- [ ] The figure is 2D unless light 3D materially improves spatial understanding.
- [ ] One focal mechanism is clear. Accents use strong strokes, lighter dots and pale fills. Additional hues identify requested distinctions.
- [ ] Every distinction survives grayscale viewing.
- [ ] Labels and arrows are absent unless essential or requested. All visible text is opaque black (`#000000`), editable, horizontal, at least 20 units and clear of lines.
- [ ] Leaders do not cross; flow arrows cannot be mistaken for leaders.
- [ ] Supporting context stays in the accompanying note; additional panels appear only when requested.
- [ ] `<title>`, `<desc>`, `role="img"`, and unique IDs are present.
- [ ] The SVG contains no raster image, script, external font, URL, or data URI.
