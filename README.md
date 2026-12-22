# PhD Skills

Seven reusable skills for reading papers, writing about research, and preparing figures and reports. Open any skill below to read its instructions, or install the collection as a Codex plugin.

## Browse the skills

| Skill | Use it to |
| --- | --- |
| [Talk to Me](plugins/phd-skills/skills/talk-to-me/SKILL.md) | Evaluate a paper’s argument on its own terms and against established knowledge. |
| [Structured Abstract](plugins/phd-skills/skills/structured-abstract/SKILL.md) | Turn research notes or a manuscript into a research blueprint or a structured abstract. |
| [Anti-Defensive Writing](plugins/phd-skills/skills/anti-defensive-writing/SKILL.md) | Write more directly while preserving qualifications that affect the claims. |
| [Academic Humanizer](plugins/phd-skills/skills/academic-humanizer/SKILL.md) | Edit academic prose and proposals while preserving the author’s evidence, citations, and voice. |
| [Pyplot Setup](plugins/phd-skills/skills/pyplot-setup/SKILL.md) | Format Matplotlib plots for publication and check them at their final size. |
| [Schematic Skill](plugins/phd-skills/skills/schematic-skill/SKILL.md) | Draw an editable scientific SVG or check an existing illustration for clarity and accuracy. |
| [Joule PDF](plugins/phd-skills/skills/joule-pdf/SKILL.md) | Turn approved Markdown into a Joule-inspired technical PDF while retaining original figures. |

## Install in Codex

Add this repository as a marketplace from a terminal.

```sh
codex plugin marketplace add leviyuli/PhD-skills
```

Restart the Codex desktop app, open **Plugins**, choose the **PhD Skills** marketplace, and install **PhD Skills**. Start a new chat. In the Codex CLI, you can also open `/plugins` to choose the marketplace and install the plugin.

To try a local checkout, run `codex plugin marketplace add .` from the repository root. To refresh a registered GitHub copy later, run `codex plugin marketplace upgrade phd-skills` and reopen Codex. [Codex marketplace setup](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli)

Try asking, “Use Talk to Me to assess whether this paper’s conclusions follow from its results.” Talk to Me can draw on the bundled writing skills. Joule PDF uses Schematic Skill to review illustrations and Pyplot Setup to review plots, applying both to mixed figures while preserving the original artwork.

Plotting uses Python with Matplotlib. The SVG validator uses Python 3. PDF rendering uses Node.js with Marked and Playwright and a supported browser. The linked skill pages contain their usage details.

## Sources and credits

- Talk to Me and Joule PDF come from [talk_to_me-skill](https://github.com/leviyuli/talk_to_me-skill) and [Reportpdf-skill](https://github.com/leviyuli/Reportpdf-skill).
- Pyplot Setup, Structured Abstract, Schematic Skill, Anti-Defensive Writing, and Academic Humanizer were collected from their installed copies. The schematic style guide and analysis are included. Supply the original examples PDF separately to compare against it.
- See the [Academic Humanizer license](plugins/phd-skills/skills/academic-humanizer/LICENSE) and the [Scientific Colour Maps license](plugins/phd-skills/skills/pyplot-setup/ScientificColourMaps8/1LICENCE.pdf) for the bundled third-party materials.
