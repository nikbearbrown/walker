"""Synthetic rig/weight/action test. Run only in a fresh background Blender process."""
from pathlib import Path
import hashlib
import json
import math
import sys
import bpy

if not bpy.app.background:
    raise RuntimeError("Requires background Blender")
if len(sys.argv) < 2 or "--" not in sys.argv:
    raise RuntimeError("Pass an output directory after --")
out = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
out.mkdir(parents=True, exist_ok=True)
result_file = out / "pose-smoke.json"
blend_file = out / "pose-smoke.blend"
if result_file.exists() or blend_file.exists():
    raise FileExistsError("Use a fresh output directory")
# --factory-startup plus this guard prevents editing an existing project.
if bpy.data.filepath:
    raise RuntimeError("Refusing to modify an existing .blend")
for obj in list(bpy.context.scene.objects):
    bpy.data.objects.remove(obj, do_unlink=True)
scene = bpy.context.scene
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 49

# Four rings, capped at each end; small nonrepresentational test mesh.
verts = [(0.20 * math.cos(i * math.tau / 8), 0.20 * math.sin(i * math.tau / 8), z)
         for z in (0.0, 0.45, 0.8, 1.2) for i in range(8)]
faces = [(r*8+i, r*8+(i+1)%8, (r+1)*8+(i+1)%8, (r+1)*8+i)
         for r in range(3) for i in range(8)]
faces.extend([tuple(reversed(range(8))), tuple(range(24, 32))])
mesh = bpy.data.meshes.new("SmokeMesh")
mesh.from_pydata(verts, [], faces)
mesh.update()
obj = bpy.data.objects.new("SmokeMesh", mesh)
scene.collection.objects.link(obj)

arm_data = bpy.data.armatures.new("SmokeRig")
rig = bpy.data.objects.new("SmokeRig", arm_data)
scene.collection.objects.link(rig)
bpy.context.view_layer.objects.active = rig
rig.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
root = arm_data.edit_bones.new("root")
root.head = (0, 0, 0)
root.tail = (0, 0, 0.45)
head = arm_data.edit_bones.new("head")
head.head = root.tail
head.tail = (0, 0, 1.15)
head.parent = root
head.use_connect = True
bpy.ops.object.mode_set(mode="OBJECT")
vg_root = obj.vertex_groups.new(name="root")
vg_head = obj.vertex_groups.new(name="head")
for vertex in mesh.vertices:
    w = max(0.0, min(1.0, (vertex.co.z - 0.25) / 0.5))
    if w < 1:
        vg_root.add([vertex.index], 1 - w, "REPLACE")
    if w > 0:
        vg_head.add([vertex.index], w, "REPLACE")
arm = obj.modifiers.new("SmokeArmature", "ARMATURE")
arm.object = rig

pb = rig.pose.bones["head"]
pb.rotation_mode = "XYZ"
for frame, angle in ((1, 0), (25, 25), (49, -20)):
    pb.rotation_euler = (math.radians(angle), 0, 0)
    pb.keyframe_insert("rotation_euler", frame=frame)
rig.animation_data.action.name = "SmokePose"

def eval_positions(frame):
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    m = evaluated.to_mesh()
    data = [v.co.copy() for v in m.vertices]
    evaluated.to_mesh_clear()
    return data

neutral = eval_positions(1)
turned = eval_positions(25)
other = eval_positions(49)
weight_errors = sum(abs(sum(g.weight for g in v.groups) - 1.0) > 1e-6 for v in mesh.vertices)
delta = max((a - b).length for a, b in zip(neutral, turned))
delta_other = max((a - b).length for a, b in zip(turned, other))
roots = [b.name for b in arm_data.bones if b.parent is None]
assert weight_errors == 0 and roots == ["root"]
assert delta > 0.1 and delta_other > 0.1
assert (turned[0] - neutral[0]).length < 1e-6
assert rig.animation_data.action is not None
scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(blend_file))
receipt = dict(blender=bpy.app.version_string, vertices=len(mesh.vertices),
               bones=[b.name for b in arm_data.bones], frames=[1,25,49],
               weight_errors=weight_errors, root_bones=roots,
               max_neutral_to_pose_delta=delta, max_pose_to_pose_delta=delta_other,
               root_vertex_held=True, blend_sha256=hashlib.sha256(blend_file.read_bytes()).hexdigest(),
               status="synthetic-fixture-pass")
result_file.write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps(receipt, indent=2))
