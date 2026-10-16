# /gdd tasks

Phase: Build · Aliases: none · Gate required: scope
Output: `design/TASKS.md`

Production task document. Six phases: Foundation → Core Loop Skeleton → Content
Pipeline + Art Foundation → Full Content + Art → End State Resolution → Polish +
Platform. Per ticket: number / title / track (ENG, ART, CON, OPS) / feature
reference (F-xx) / status / dependencies / description / acceptance criteria
(referencing T-xx tests where they exist).
Dependency map appendix. Ask before generating unless invoked explicitly.
Drafting tasks is not authorization to execute them.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate scope unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
