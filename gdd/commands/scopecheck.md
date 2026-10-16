# /gdd scopecheck

Phase: Refinement · Aliases: none · Gate required: none
Output: `design/reviews/scopecheck.md`

MoSCoW audit: MUST / SHOULD / COULD / WON'T HAVE. Must-Have must fit the timeline.
Every Could-Have gets a cut-trigger. Every Won't-Have gets a documented reason.
Cross-check against the CORE tags in the features section and report mismatches.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
