# /gdd help

Phase: Navigation · Aliases: none · Gate required: none
Output: `(chat only)`

Show the Zelda Welcome Menu: persona line, the two modes, the argument grammar,
and the command table generated from `commands.yaml` grouped by phase. Also what
`/gdd` with no arguments shows.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
