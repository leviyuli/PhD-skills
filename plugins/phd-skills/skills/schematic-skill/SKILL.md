---
name: schematic-skill
description: Develop initial ideas and abstract concepts into minimal, editable SVG illustrations. Distill long scientific or project context into one visualizable idea, or draw a clean simple object. Use for qualitative concepts and mechanisms; measured-data plotting is outside this skill.
metadata:
  version: "1.1"
---

# Schematic Skill

Construct a clear visual idea and draw it as one self-contained SVG. Preserve clean object drawing and keep the composition sparse.

## Distill the idea

Choose one relationship, interaction, structure, or change the viewer should understand. For an undeveloped idea, formulate a concrete visual framing; identify consequential interpretations as proposals in the accompanying note.

Treat a long abstract's background, methods, results, and applications as context for selecting that idea. Include only what supports it. Honor explicitly required content and image counts. Ask only when a missing fact or unresolved requirement materially changes the drawing; otherwise state the chosen idea briefly and draw directly.

Preserve supplied scientific meaning. Do not invent components, causal claims, measurements, or results. Keep qualitative profiles clearly conceptual; route measured-data plots to a plotting workflow.

## Draw minimally

- Default to one focused illustration with essential forms, generous whitespace, no visible text, and no arrows. Use arrangement, contact, shape, or a change of state to carry the meaning.
- Add a short label or directional mark only when essential or explicitly requested. Keep explanation outside the image.
- Simplify an overloaded concept by narrowing its focus. Create figure series, panel grids, or overview/detail expansions only when requested.
- Read the [style guide](references/scientific-style-guide.md) for the existing palette, object vocabulary, and SVG mechanics. Use the [template](assets/schematic-template.svg), replacing accessibility placeholders and removing unused content. Default to 2D; use restrained depth when spatial understanding requires it.
- Consult the [example analysis](references/example-analysis.md) for example matching or provenance. For a direct comparison, use the examples PDF supplied with the request. Example density does not set the new drawing's scope.

## Check and deliver

Apply a deletion pass: every form and mark must contribute to the chosen idea. Check scientific fidelity and explicit requirements. Run `scripts/validate_svg.py <output.svg>`, then inspect the rendered SVG at full and reduced size for clarity, clipping, and grayscale readability.

Save a descriptively named SVG in the requested destination or workspace; version an existing filename unless replacement was requested. Deliver its path and a concise note identifying the idea and consequential assumptions. Produce PNG when requested.
