# /gdd deck

Phase: Walker additions · Aliases: `/gdd slides` · Gate required: none
Output: `design/DECK.html (+ design/diagrams/*.svg)`

Slide deck for the current GDD, for people who review a design in a room rather
than in a file. Self-contained HTML in `design/DECK.html` (arrow keys / space to
advance, no external dependencies), one idea per slide, Zelda's register.

VISUALS CONTRACT (also binding on `draft`, `reverse`, and `g1`):
1. Use what the project already has before drawing anything: rendered game
   captures, gallery frames, existing design SVG/PNG, evidence screenshots.
   Reference them by relative path; never copy or re-encode them. Caption each
   with what it proves and its provenance (`[OBSERVED]` capture vs design art).
2. Draw the rest as SVG in `design/diagrams/`: the core loop at three scales,
   the session state machine, the level/task flow, the obstacle taxonomy, the
   feature dependency map. Every diagram carries a title, a one-line desc, and
   the IDs it references (M-xx, S-xx, F-xx). Same palette as the game.
3. Everything that is neither existing art nor a diagram is a text slide:
   vision, pillars, PX Goals, CORE percentage, top 3 risks, open questions.
4. A slide that repeats a paragraph of the GDD is wrong. Slides carry the
   claim; the GDD carries the argument. Link each slide to its section.
5. Mark proposed elements dashed and observed elements solid, in diagrams and
   in slides alike, so a viewer can see what exists without reading the tags.

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
