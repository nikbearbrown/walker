---
name: blender-pose-animation
description: Build an editable Blender character armature and animate test poses, evaluate deformation and timing, and deliver repeatable silent pose/contact-sheet and turntable tests. Supports rigid stylized puppets, partial busts, and full-body rigs with Blender 4.4+/5.x local Python.
---

# Blender rig and pose animation

## Setup

Install Blender from https://www.blender.org/download/ and open an independent
working copy of the approved source. Use the local GUI for visual review;
use a separate background Blender process and checked-in scripts for repeatable
production. Never run destructive examples against a user's open original.
Record Blender version, frame rate, coordinate convention, input/output checksums,
and the exact command. No external paid rendering, image uploads, narration or
music are implied.

```sh
# macOS
/Applications/Blender.app/Contents/MacOS/Blender --background --factory-startup --python-exit-code 1 --python script.py -- args
# Linux / Windows (use installed blender executable)
blender --background --factory-startup --python-exit-code 1 --python script.py -- args
```

Do not guess APIs across Blender versions. On 4.4+ actions are slot-aware; on
5.x don't access removed `Action.fcurves` directly. Start with `keyframe_insert`
on objects or pose bones and use the active slot's channelbag (see the official
animation API) if curves are needed. Create bone rest geometry in Edit mode and
pose transforms in Pose mode; return to Object mode before saving. Check the
active object, mode and requested bone before each contextual operator.

## 1. Select the minimum honest rig

- Choose supported actions before adding bones. Confirm character forward,
  rest pose, intended joints and limits. Preserve approved silhouette and
  textures. For a bust, a root, chest, neck and head may suffice: test lean,
  nod, tilt and turn. Do not add unsupported limb or expression controls for
  absent/fused geometry.
- For a segmented or carved puppet, use rigid segments parented to the
  appropriate bones, rigid accessories travelling with the head, and limited
  rotation for physical-feeling joints. For a smooth mesh, bind using armature
  modifiers and named vertex groups with normalized weights. Automatic weights
  are only a starting point; inspect and correct difficult areas.
- Establish a stable hierarchy, one root, semantic bone names and clearly
  labeled controls. Place and record pivots. Use forward kinematics for
  head and torso; use IK with tested pole vectors and target constraints for
  grounded feet or reaching hands only when the geometry and shot demand
  these. Keep controls separate from deform bones where useful. Don't enable
  arbitrary scripts or auto-run drivers to make a rig work.
- Shape keys are possible for expressions only when topology supports them.
  A static face or texture cannot blink or articulate speech by command alone.
  Make blink/jaw/smile independent controls incrementally when the artist
  approves editable geometry. Do not add lip sync implicitly.

## 2. Pose slate and silent motion test

Create named test poses relevant to the available rig. Neutral bind/rest,
small turn left/right, nod, head tilt and body lean are sufficient for a bust.
For a genuine full-body rig add reach/contact, weight shift, step or crouch,
and a recovery. Use small plausible limits first; extreme positions should
expose failures rather than be treated as aesthetic deliverables.

Frame front, profile and three-quarter views with comparable cameras and
lighting. Include a rest view and the same test-pose views. Show the artist
selected stills, plus a short silent contiguous animation. Camera movement
is not proof the character deforms: record actual pose channels for every
pose. Document which poses or controls cannot work and why.

- Block strong key poses with stepped interpolation for stop-motion style,
  or block first then spline for fluid animation. Use sufficient holds and
  purposeful gestures. Confirm the requested fps and any held-frame cadence.
- Check ease/spacing, motion arcs, follow-through, silhouette and readable
  direction of attention. Compare adjacent rendered frames for flicker, props
  passing through hands, clipping of garments, unstable glasses, and faces
  losing shape. With a rigid puppet, do not treat limited deformation as a
  defect by itself.
- Keep the artist's approval separate from technical results. A scene with
  valid weights can still look wrong, and one appealing render does not prove
  all other frames work.

## 3. Verification and handoff

Before/after audit: confirm input bytes are unchanged; count evaluated meshes,
bones and action channels; every intended deforming vertex has finite normalized
weights (flag unweighted vertices); validate parent hierarchy, modifiers, packed
textures, frame range, and bone transforms. Sample neutral and distinct pose
frames and confirm that evaluated vertex positions actually change when posing.
For intended rigid zones, compare local shape/area behavior. Render the exact
test frames and record their IDs. If export is required, do it from a copy,
not by clearing the source constraints. Reopen exported GLB in a fresh session
and validate both hierarchy and animation; intended target runtime import must
be separately checked. Walker game projects also use its existing `BLENDER.md`
contract and validator. A passed smoke test does not prove a particular
character's skinning or artistic quality.

Deliver incremented .blend, separate original file, reusable script(s), pose
contact sheet/motion preview, approval notes, input/output hashes, and explicit
limitations. Keep versions before and after rigging for local Blender editing.
Do not publish/share or auto-enroll a student or author in external services.

## Local synthetic smoke test

Run the included `tools/pose_smoke.py` only in a fresh background process.
It creates a tiny synthetic mesh, one deforming head chain and distinct
keyframes; it tests weights, root hierarchy, and actual evaluated vertex
movement. It never opens a character file or uses external services.
It demonstrates API behavior, not quality of a real character.

```sh
blender --background --factory-startup --python-exit-code 1 --python blender-pose-animation/tools/pose_smoke.py -- /tmp/pose-smoke-output
```

## Copy-paste review prompt

> Read this skill plus the character-prep skill, and work on a new Blender
> copy. Build only the rig supported by my current mesh. Give me neutral,
> left/right turn, nod, tilt and lean with named controls, and a short
> silent motion test plus corresponding front and side views. Check
> weighted vertices, constraints, poses, mesh deformation and actual output
> files. Do not claim full-body motion or change facial identity unless
> I approve additional geometry. Let me judge the motion before further
> cleanup or full film rendering.
