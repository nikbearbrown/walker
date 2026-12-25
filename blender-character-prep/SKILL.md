---
name: blender-character-prep
description: Prepare a stylized 3D character, puppet, or generated GLB for Blender rigging and animation; compare source views, inspect mesh topology and textures, separate editable parts, retopologize only after a human approves the silhouette, and preserve source files.
---

# Blender character preparation

Use this skill before rigging a generated 3D character. The artist owns the
identity, proportions, design, and artistic judgment; the agent proposes
editable, reversible changes and reports reproducible evidence.

## Intake and boundaries

1. Ask which model and visual references are authorized, what actions the
   character needs, and which features may change. Prefer supplied stylized
   puppet images. Do not upload references or run paid services.
2. Record source file checksum, dimensions, axis, scale, material/texture
   count, packed images, object count and evaluated mesh vertex/face/triangle
   counts. Inspect front, profile, back, and three-quarter views under the same
   lighting. Mark missing angles unknown: do not treat an imagined rear view
   as a measured human likeness.
3. Save an independent working .blend; retain original input unchanged.
   Store source art outside export collections. Put scripts, the review
   images, measurements and decisions next to the working file, using
   relative paths. Never overwrite a source model or delete unrelated files.

## Checkpoint A: select the geometry

- Make a storyboard or reference sheet of the supplied puppet images and
  matched views of each candidate. List what is directly visible versus
  inferred.
- Judge silhouette, clothing boundaries, eye/glasses alignment, nose/mouth,
  head-to-neck proportions, texture seams and surface fidelity at intended
  shot size. Triangle count alone is not quality. Ask the artist to choose
  a candidate and specify the first change.
- Treat generated busts as busts: cropped or fused hands, arms, legs, eyes,
  mouth parts and glasses are not animation-ready controls. Ask whether the
  artist wants a rigid puppet, a head/torso-only rig, or a remodeled full body.
  Do not inflate an existing bust into a full-body likeness.

## Checkpoint B: prepare an editable copy

- Name each object and mesh consistently; preserve the imported mesh in a
  hidden, non-exported source collection. Apply transforms only on the
  working copy and document the new reference frame. Keep material texture
  mapping when reasonable.
- Separate rigid accessories, head, outer garments or limb segments only
  where actually present. Model hidden or missing geometry only with an
  explicit approved design. For a carved puppet, separate rigid pieces with
  plausible pivots can work better than smooth human deformation.
- If topology blocks intended motion, make a new low-density working mesh
  with loops around neck, shoulders, eyelids, mouth, elbows and knees only
  as applicable. Use the original as a shape/texture reference. Automated
  decimation or remesh can destroy UVs, eyelid detail or glasses. Compare
  silhouettes and appearance, and transfer/bake textures onto the new UVs
  only where needed. Inspect seam, normals, intersecting geometry, and
  any holes the operation caused at both rest and representative bend.
- Make a neutral pose and document local pivot axes. Do not call a mesh
  animation-ready just because it contains bones. Advance only after the
  artist selects the visible result.

## Checkpoint C: handoff

Hand off the approved working scene, source checksum manifest, views,
topology and material measurements, editable part list, and proposed
deformation zones. State scale and unit convention—unmeasured generated
model proportions are not real physical dimensions.

Then use the companion `blender-pose-animation` skill for rig and motion
checks. In Walker, use `BLENDER.md` and `scripts/blender/` as the
game-asset export contract; in a film repository, choose cinematic shot
requirements and do not impose engine budgets as artistic quality scores.

## Copy-paste starting prompt

> Inspect the authorized model and stylized reference images, read this
> skill, preserve all originals, and give me three matched views and a mesh
> audit. Tell me which existing features are rigid, which can deform, and
> which parts would have to be rebuilt. Propose one bounded adjustment.
> Pause until I select a candidate and approve the adjustment. Do not use
> external generation or upload reference images.
