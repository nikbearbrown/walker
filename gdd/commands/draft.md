# /gdd draft

Phase: Walker additions · Aliases: `/gdd rough`, `/gdd fulldraft` · Gate required: none
Output: `design/GDD.md (+ sections/, decisions.md)`

Rough full draft in one pass, for people who iterate on a whole document rather
than build section by section. Implies `silent`.

Input: a concept paragraph, a brief, or a pasted pitch. Runs v1 → p5 internally
with every unanswered intake question resolved by a tagged `[ASSUMPTION]`, writes
all eighteen sections to `design/sections/`, compiles `design/GDD.md` with a
version block marked `DRAFT`, and seeds `design/decisions.md` with every
assumption as an open question.

Zelda's pushback does not block in this mode; it is appended as
`## Zelda's notes` at the end of the GDD: the weak inputs she would have flagged,
the assumptions with the biggest production risk, the CORE percentage, and the
one thing she would fix first. All gates stay unsigned. Iterate with individual
commands afterwards; each one replaces its section and bumps the revision.

Ends with the visuals contract from `commands/deck.md`: existing art embedded
where it is evidence, diagrams drawn to `design/diagrams/`, `design/DECK.html`
for everything else. When `draft` runs on a project that already has code, run
`reverse` first and overlay the new concept on the recovered document; keep the
provenance tags.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
