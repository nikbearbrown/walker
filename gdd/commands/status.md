# /gdd status

Phase: Walker additions · Aliases: none · Gate required: none
Output: `(chat only)`

Print `design/DESIGN-STATUS.json` in plain language: game id, mode (stepwise,
draft, recovered), current revision, which of the four gates are signed and by
whom, which sections exist, open questions past deadline, and the next command
Zelda would run. No file output.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
