# /gdd reverse

Phase: Walker additions · Aliases: `/gdd excavate`, `/gdd fromcode`, `/gdd recover` · Gate required: none
Output: `design/GDD.md (+ IMPLEMENTATION-MAP.md, decisions.md)`

Reverse-engineer a GDD from an existing codebase. Zelda's original kit does not
have this; Walker needs it because most of its games start as recovered code.

Argument: `--path <dir>` (default: project root). Optional `--engine` override.

PASS 1 — INVENTORY (read only, no design opinions yet)
  Detect engine: `project.godot`, `Cargo.toml` with bevy, `package.json` with
  babylonjs, `Assets/` + `ProjectSettings/` (Unity). Then collect:
  - scenes / prefabs and their root node types
  - scripts and the classes, exported vars, signals they declare
  - input actions (`[input]` in project.godot or equivalent), collision layers
  - resources, save/load code, scene-transition code
  - assets by category with counts and maturity guess (L0–L4); when
    `design/asset-ledger.jsonl` exists, `python3 ${ASSET_GEN_SKILL_DIR}/tools/asset_gen.py ledger`
  - README, docs, comments, TODOs, and `git log --oneline` for design history
  Write `design/IMPLEMENTATION-MAP.md`: one row per discovered feature with its
  actual scene/script paths and line references.

PASS 2 — RECONSTRUCTION
  Fill the eighteen GDD sections from the inventory. Every claim carries one tag:
  - `[OBSERVED path:line]` the code does this
  - `[INFERRED]` the code strongly implies this; state the evidence
  - `[MISSING]` the code cannot tell you this (intent, PX Goals, target player,
    pillars almost always land here)
  Sprites do not prove a mechanic; a script without a scene does not prove a
  working feature; a TODO is not a design decision. Never invent lore.
  Numbers found in code (speeds, timers, HP) are recorded as `[OBSERVED]` tuning
  values, not as approved design.

PASS 3 — ZELDA'S READ
  Run the 7 Failure Mode audit on the recovered document. Ghost Center and
  Mechanic Mirage are expected; say what the code's structure suggests the
  vision was, marked `[INFERRED]`. Every `[MISSING]` item becomes an open
  question in `design/decisions.md` with the stakes of leaving it unanswered.
  Interactive: then run the subset of intake questions the code could not
  answer, one at a time. Silent: leave them open.

PASS 4 — VISUALS
  Apply the visuals contract from `commands/deck.md`: embed the project's own
  captures and design art where they are the evidence, draw the recovered state
  machine and level flow as SVG in `design/diagrams/`, and write `design/DECK.html`
  for the review.

`design/DESIGN-STATUS.json` gets `"mode": "recovered"` and all gates unsigned.
A recovered GDD describes what exists; it is not an approval of any of it.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
