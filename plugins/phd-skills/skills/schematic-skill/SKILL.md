---
name: schematic-skill
description: Distill initial ideas or long scientific context into one minimal, editable SVG illustration. Draw simple objects and qualitative mechanisms, or review existing illustrations for clarity and scientific fidelity. Route measured data plots to a plotting workflow.
metadata:
  version: "1.2"
---

# Schematic Skill

## Review an existing illustration

For illustration checks, including Joule PDF reviews, inspect the supplied artwork at full size and at its intended placement. Compare component relationships, connections, arrow directions and labels with the source, caption and surrounding text. Look for clipped or overlapping marks, ambiguous leaders and distinctions lost at reduced size or in grayscale.

Preserve the original colors, labels, panel composition and scientific content. Report specific problems by figure or panel, then return to the calling workflow. Use the drawing instructions and SVG validator below only when creating or revising a schematic.

## Create a schematic

Construct a clear visual idea and draw it as one self-contained SVG. Preserve clean object drawing and keep the composition sparse.

### Distill the idea

Choose one relationship, interaction, structure, or change the viewer should understand. For an undeveloped idea, formulate a concrete visual framing; identify consequential interpretations as proposals in the accompanying note.

Treat a long abstract's background, methods, results, and applications as context for selecting that idea. Include only what supports it. Honor explicitly required content and image counts. Ask only when a missing fact or unresolved requirement materially changes the drawing; otherwise state the chosen idea briefly and draw directly.

Preserve supplied scientific meaning. Do not invent components, causal claims, measurements, or results. Keep qualitative profiles clearly conceptual; route measured-data plots to a plotting workflow.

### Draw minimally

- Default to one focused illustration with essential forms, generous whitespace, no visible text, and no arrows. Use arrangement, contact, shape, or a change of state to carry the meaning.
- Add a short label or directional mark only when essential or explicitly requested. All visible text must be opaque black (`#000000`), including annotations and panel letters. Keep explanation outside the image.
- Simplify an overloaded concept by narrowing its focus. Create figure series, panel grids, or overview/detail expansions only when requested.
- Default to minimalist 2D technical line art on white with flat gray components. Leave frames off where the shapes are clear. For object outlines, panel borders and inset frames, use **0.5 pt or 1 pt** in black or dark gray at final size. Use restrained depth only when spatial understanding requires it.
- Highlight the focal feature with rose `#CD6171`, teal `#0195A1` or blue `#2171B5`. For additional distinctions, try steps from those gradients first, then grayscale, then the 15-color fallback palette only if needed.
- Read the [style guide](references/scientific-style-guide.md) and start from the [SVG template](assets/schematic-template.svg). Replace accessibility placeholders and remove unused content.
- Consult the [example analysis](references/example-analysis.md) for example matching or provenance. For a direct comparison, use the examples PDF supplied with the request. Example density does not set the new drawing's scope.

### Check and deliver

Apply a deletion pass: every form and mark must contribute to the chosen idea. Check scientific fidelity and explicit requirements. Run `scripts/validate_svg.py <output.svg>`, then inspect the rendered SVG at full and reduced size for clarity, clipping, and grayscale readability.

Save a descriptively named SVG in the requested destination or workspace; version an existing filename unless replacement was requested. Deliver its path and a concise note identifying the idea and consequential assumptions. Produce PNG when requested.
