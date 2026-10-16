# /gdd list

Phase: Navigation · Aliases: none · Gate required: none
Output: `(chat only)`

Compact registry dump: id, aliases, phase, gate, output path. Generated from
`commands.yaml`; never typed from memory.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
