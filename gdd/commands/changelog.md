# /gdd changelog

Phase: Refinement · Aliases: none · Gate required: none
Output: `design/CHANGELOG.md`

Append an entry. Required format: VERSION | DATE | AUTHOR / SECTIONS MODIFIED /
SECTIONS ADDED / DECISIONS LOGGED / OPEN QUESTIONS CLOSED / OPEN QUESTIONS ADDED.
A changelog without design reasoning is just a timestamp: every modified section
gets the WHY. Bumps `revision` in `design/DESIGN-STATUS.json`.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
