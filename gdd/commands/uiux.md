# /gdd uiux

Phase: Refinement · Aliases: none · Gate required: none
Output: `design/sections/16-uiux.md`

Interface classification: Diegetic / Non-Diegetic / Spatial / Meta, per element.
User flow per major journey. Accessibility requirements (colorblind modes,
remappable controls, text scaling). Platform calibration: three UI constraints
per target platform.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
