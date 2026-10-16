# /gdd logline

Phase: Refinement · Aliases: none · Gate required: none
Output: `design/reviews/logline.md`

Write or stress-test the logline. Score Clarity / Specificity / Conflict / Player
Agency, 1–5 each. Rewrite any score below 4 with one named change.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
