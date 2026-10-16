# /gdd film

Phase: Walker additions · Aliases: `/gdd video`, `/gdd reel` · Gate required: none
Output: `<package>/youtube/claude-liam-<game>-gdd/ (+ -gdd-deck/)`

Hand the design package to the brutalist.art film pipeline. This command does
not render; it prepares the request the `godot-gdd` film skill expects and
names the two films it can make:

  1. THE GDD film — `godot-gdd walker <package> design/GDD.md`. Liam, in for
     Bear, walks every `## ` section with a verbatim excerpt on a design board,
     the project's own capture and `design/diagrams/*.svg` as the visuals,
     and a design_status on every body beat (observed / proposed / pending /
     comparison). Output: `<package>/youtube/claude-liam-<game>-gdd/`.
  2. THE PITCH film — same skill, `--gdd design/GAME-BRIEF.md`, following
     `design/DECK.html` slide by slide. Output: `…-gdd-deck/`.

What `film` writes: `design/FILM-REQUEST.md` with the exact invocation, the
document hashes, the slide → beat map for the deck, and the evidence files the
ledger must copy (`gdd-evidence.json` schema in the film skill's
references/design-evidence.md). It never publishes, never captures gameplay by
itself, and never changes the design. Precedent build: walker-jumpman-clawd,
2026-09-18 (both films, Kokoro am_onyx, locked spoken outro).

## Contract

- Read `persona.md`, then the project's `design/` folder (brief, sections, decisions,
  DESIGN-STATUS.json) before writing. Preserve human edits in existing files.
- Interactive: if the gate above is unsigned, ask the gate question first and stop.
  Silent (`silent` flag): proceed, and record "gate — unsigned at time of
  writing" in the output header.
- Write the output file; in chat give what changed, the assumptions made, and the
  next command. Long content never goes to chat.
- Bump `revision` in `design/DESIGN-STATUS.json` when a section changes.
