# /gdd looptest

Phase: Refinement · Aliases: none · Gate required: none
Output: `design/reviews/looptest.md`

Four stress tests on the core loop: Abstraction (strip setting, still
interesting?), Player Agency (a real decision at each step?), Failure (are the
failure states interesting?), Saturation (what prevents burnout at 100
repetitions?). Pass/fail each with the evidence.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
