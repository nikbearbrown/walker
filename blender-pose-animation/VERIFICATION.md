# Verification

On December 24, 2026, the included synthetic fixture was executed in Blender
5.1.2 as a fresh background factory-startup process. It produced an actual
`pose-smoke.blend` and JSON result: 32 vertices, two bones (`root`, `head`),
one root; no vertex weight sum errors; the root-weighted test vertex remained
fixed. Between frame 1 and 25, maximum evaluated vertex displacement was
0.3360 Blender units; between frames 25 and 49 it was 0.5941. The fixture
contains one pose action. This demonstrates actual mesh motion, not the
quality of any student's model or their particular rig.

Reopening the saved .blend in an independent Blender process also confirmed
the two-bone armature, assigned action and armature modifier.
