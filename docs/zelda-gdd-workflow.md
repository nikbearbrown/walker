# Zelda / GDD — Walker design workflow

Status: **installable skill**, September 18, 2026. The `/gdd <command> [target] [silent]` surface is implemented by the [`gdd/` skill](../gdd/SKILL.md), which `publish.sh` installs into every generated game repo beside `asset-gen` (as `/gdd` for Claude, `$gdd` for Codex). The persona is the upstream Zelda in [gdd/persona.md](../gdd/persona.md); the command table below is generated from [gdd/commands.yaml](../gdd/commands.yaml). No `walker gdd` shell binary exists; that remains a future adapter.

Start with the separate worked-example repository: [walker-jumpman brief](https://github.com/nikbearbrown/walker-jumpman/blob/main/GAME-BRIEF.md), [detailed GDD](https://github.com/nikbearbrown/walker-jumpman/blob/main/GDD.md), and [design status](https://github.com/nikbearbrown/walker-jumpman/blob/main/DESIGN-STATUS.json). Example files are not bundled with the framework.

## What Zelda produces

A rough concept becomes a short game brief, then a detailed, Godot-aware GDD. The brief expresses what the player does and why. The GDD specifies the mechanics, boundaries, scene responsibilities, content, failures, and tests. It is a living specification, not a claim that a game exists.

Proposed command surfaces are `/gdd <command>` in an agent session and `walker gdd <command>` in a future local adapter. Short identifiers such as `v1` are aliases, not additional independent commands. For example, a future `/gdd mechanics` is equivalent to `/gdd s1`.

| Phase | Canonical commands and aliases | Output |
|---|---|---|
| Vision | intake/v1, pillars/v2, loop/v3, px/v4 | Brief, design pillars, decisions, experience goals |
| Systems | mechanics/s1, systems/s2, progression/s3, edge/s4 | Behavioral rules, state/dependency models, edge cases |
| World | world/w1, narrative/w2, characters/w3, art/w4, audio/w5 (sound) | Gameplay-relevant setting and story, art direction, sound and music, or reasoned N/A |
| Scope | features/p1, outofscope/p2, technical/p3, risks/p4, openlog/p5 | Bounded MVP, engine contract, risks, decision log |
| Compilation/review | fulldoc/g1, critique/g2, onepager/g3, newmember/g4 | Eighteen-section GDD and targeted review |
| Optional outputs | tasks, edu | Requested production tickets; opt-in educational audit |
| Refinement | logline, fantasy, comparable, looptest, scopecheck, failmodes, changelog, uiux | Focused design improvements |
| Walker additions | reverse (excavate/fromcode/recover), draft (rough/fulldraft), deck (slides), film (video/reel), status | GDD recovered from an existing codebase; one-pass rough draft to iterate on; slide deck + diagrams under a visuals contract; project state |
| Navigation | help, list, show | Welcome menu, registry, or a command's spec and requirements |

Thirty-two design commands come from upstream Zelda, five are Walker additions, three are navigation; `help` and `list` read the count from the registry rather than a header.

## Three ways in

- **Step by step** (`v1` → `g1`, interactive). Zelda argues, four human gates get signed in `design/DESIGN-STATUS.json`.
- **Rough whole, then iterate** (`draft`). Every section written in one silent pass with `[ASSUMPTION]` tags and Zelda's notes appended; rerun any command to replace its section.
- **From code** (`reverse --path <dir>`). Inventory the project, write `design/IMPLEMENTATION-MAP.md`, then a GDD where each claim is `[OBSERVED path:line]`, `[INFERRED]`, or `[MISSING]`. The missing items become the open-questions log; `v1` then fills in the intent code cannot carry.

`silent` on any command skips questions and gates for that call only.

## Walker handoffs

| Stage | Input and action | Output / boundary |
|---|---|---|
| Game brief | Refine intent into a brief and GDD; make assumptions visible | Human-reviewed target revision before authorized build |
| Build | Implement an approved, bounded slice in Godot | Runnable project plus implementation map, not a completion claim |
| Playtest | Exercise mechanics and observe humans using the game | Recorded attempts, measurements, and human feedback |
| Inspect | Compare observations with requirement IDs | Defects, unresolved design hypotheses, prioritized next change |
| Revise | Propose or implement authorized changes; rerun affected tests | New revision, rationale, updated evidence; approvals may become stale |
| Export | Produce and test the agreed local target | Versioned package and evidence; publication remains separate |

## Files and ownership

New game IDs, directories, and repository names start with `walker-`, per Bear's naming requirement. The first example is the separate `walker-jumpman` repository. Keep game implementations and recovered asset collections outside the tracked framework source.

For `walker-jumpman`, `GDD.md` is the authored specification and `GAME-BRIEF.md` is its concise companion. `DESIGN-STATUS.json` records revision identity, assumptions, and approval/runtime state; it does not duplicate the GDD's narrative. No generated consolidator is installed, so do not label hand-authored content as compiler output.

A future implementation map should connect each feature ID to actual scene/script paths. Keep a proposed path clearly marked until it exists. Test results must refer to the design revision and actual build they exercised. A newer GDD does not retroactively validate an older build.

## Reusable requests

These are natural-language requests an agent can handle with the prompt, not shell commands:

- “Read Zelda's Walker instructions. Turn this concept into a Godot game brief; ask only what materially changes the game.”
- “Expand the brief into the eighteen-section GDD. Label assumptions, specify failure/reset rules, and map mechanics to acceptance tests.”
- “Critique this GDD against the seven Zelda failure modes. Cite the actual sections; do not invent implementation evidence.”
- “Compare these playtest observations with the GDD. Propose the smallest revision that addresses the problem.”
- “Generate production tasks from the approved GDD with dependencies and acceptance criteria.” This last request explicitly authorizes task drafting, not execution.

## Integration work still required

Gate validation is a convention the skill follows, not code that enforces it. Still unbuilt: a `walker gdd` shell adapter, Godot discovery and test/capture orchestration tied to T-xx ids, and export checks. Retain upstream Godogen attribution. The skill source lives in `gdd/`; `publish.sh` is the only thing that creates a `.claude/skills/` or `.agents/skills/` directory, and only in the target repo.
