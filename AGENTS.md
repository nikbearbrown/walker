# Walker Framework Source Repo

This is the active Walker framework, incorporating the Godogen source publisher.
`legacy/` preserves the earlier Unity-first framework as historical reference;
its nested instructions apply only to that archived tree. Game examples and
video workspaces are excluded from this repository and published separately.

This repository is not a published game repo. It is the source that `publish.sh` renders into a runtime game repo for a chosen engine and host agent.

## Source Layout

- `prompts/runtime.md` — the engine-agnostic runtime manifest text
- `asset-gen/` — the asset-generation skill (CLI tools + docs)
- `gdd/` — the Zelda GDD skill: `persona.md`, `commands.yaml` registry, one spec per command in `commands/`, `templates/` for a fresh `design/` folder. Both skills ship in every published repo
- `engines/babylon.md`, `engines/godot.md`, `engines/bevy.md` — per-engine guides (stack, project sketch, capture recipe, silent-failure traps)
- `publish.sh` — renders a runtime repo with `--engine {godot,bevy,babylon}`, `--agent {claude,codex}`
- `scripts/` — render helpers: `render_dir.py` (token substitution), `generate_codex_metadata.py` (Codex `openai.yaml`)
- `blender-character-prep/` and `blender-pose-animation/` — optional portable Blender character and motion skills; local-first, not automatically rendered
- `BLENDER.md` + `scripts/blender/` — portable best practices for any agent building game assets in Blender (naming, rigging, export, verification), with a validator and round-trip script. Not rendered by `publish.sh`

## Editing Rules

- Do not create or maintain `.claude/skills/` or `.agents/skills/` in this source repo.
- Don't give obvious guidance. The agent is a highly capable LLM, and the deliverable (a recorded video, or a live URL the user watches) surfaces its own mistakes — so keep the guides to what the model can't infer or discover fast.
- When you change or remove a feature, describe the new state on its own terms. Name the new thing as if it were always the design.
