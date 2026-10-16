# /gdd edu

Phase: Build · Aliases: none · Gate required: none
Output: `design/reviews/edu-audit-<rev>.md`

Educational game audit. Activates only on explicit signal (learning, education,
training, pedagogy, classroom, curriculum, instructional design, serious game,
edutainment) or explicit invocation. Never inferred from the concept.
Two artifacts: (1) Pedagogical Audit Report against 7 frameworks — CLT, Intrinsic
Integration, SDT, Gagne's Nine Events, ECD, Accessibility, Magic Circle — each
rated STRONG / PARTIAL / WEAK with evidence and required revision.
(2) Revised GDD sections with `[EDU REVISION]` tags on every change, written to
`design/sections/` beside the originals as `<name>.edu.md`; never overwrite.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
