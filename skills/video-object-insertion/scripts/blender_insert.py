#!/usr/bin/env python3
"""Assemble a static asset in an existing solved Blender scene; not a tracker."""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Matrix

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vfx_job import load_job, resolve, integer


def vector(config, name, default):
    value = config.get(name, default)
    if not isinstance(value, list) or len(value) != 3 or any(type(v) not in (float, int) or not math.isfinite(v) for v in value):
        raise ValueError(f"{name} must be three finite numbers")
    if name == "scale" and any(v <= 0 for v in value):
        raise ValueError("scale must be positive on all axes")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job", required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    job_path = Path(args.job).resolve()
    job, report = load_job(job_path)
    if job["mode"] != "object3d" or job.get("static_asset") is not True:
        raise ValueError("This helper requires object3d and explicit static_asset: true")
    cfg = job["blender"]
    base_scene = resolve(job_path.parent, cfg["base_scene"])
    output = resolve(job_path.parent, cfg["output_scene"])
    receipt = output.with_suffix(".insertion.json")
    asset = resolve(job_path.parent, job["asset"])
    if not base_scene.is_file() or base_scene.suffix.lower() != ".blend":
        raise ValueError("base_scene must be an existing aligned Blender scene")
    if output.suffix.lower() != ".blend" or output == base_scene or output.exists() or receipt.exists():
        raise ValueError("Use a new .blend output path; source/output files will not be overwritten")
    if asset.suffix.lower() not in (".glb", ".gltf", ".obj"):
        raise ValueError("Helper supports static GLB/GLTF/OBJ only")
    zero = integer(cfg["scene_frame_zero"], "scene_frame_zero")
    location = vector(cfg, "location", [0, 0, 0])
    rotation = vector(cfg, "rotation_degrees", [0, 0, 0])
    scale = vector(cfg, "scale", [1, 1, 1])
    bpy.context.preferences.filepaths.use_scripts_auto_execute = False
    bpy.ops.wm.open_mainfile(filepath=str(base_scene), load_ui=False, use_scripts=False)
    scene = bpy.context.scene
    camera = scene.objects.get(cfg["camera"])
    anchor = scene.objects.get(cfg["anchor"])
    if not camera or camera.type != "CAMERA" or not anchor or anchor == camera:
        raise ValueError("Named camera and distinct placement anchor must exist in the active scene")
    fps = float(Fraction(job["fps"]))
    if abs(scene.render.fps / scene.render.fps_base - fps) / fps > 0.00001:
        raise ValueError("Template frame rate does not match the working plate")
    if (scene.render.resolution_x, scene.render.resolution_y) != (job["width"], job["height"]):
        raise ValueError("Template dimensions do not match the working plate")
    if abs(scene.render.pixel_aspect_x / scene.render.pixel_aspect_y - 1) > 0.00001:
        raise ValueError("Template must use square pixels")
    start, end = zero + job["in_frame"], zero + job["out_frame"]
    if start < scene.frame_start or end - 1 > scene.frame_end:
        raise ValueError("Insertion interval lies outside the template scene range")
    original_objects = set(bpy.data.objects)
    if asset.suffix.lower() in (".glb", ".gltf"):
        bpy.ops.import_scene.gltf(filepath=str(asset))
    else:
        bpy.ops.wm.obj_import(filepath=str(asset))
    imported = set(bpy.data.objects) - original_objects
    meshes = [o for o in imported if o.type == "MESH"]
    if not meshes:
        raise ValueError("Asset contains no mesh geometry")
    physics = {"CLOTH", "FLUID", "SOFT_BODY", "PARTICLE_SYSTEM", "MESH_CACHE", "MESH_SEQUENCE_CACHE"}
    for obj in imported:
        keys = getattr(obj.data, "shape_keys", None)
        animated = obj.animation_data or (keys and keys.animation_data)
        if animated or obj.constraints or obj.rigid_body or any(m.type in physics for m in obj.modifiers):
            raise ValueError("Detected animation/dynamics: use native workflow with explicit asset timing")
    collection = bpy.data.collections.new("VFX_Insertion")
    scene.collection.children.link(collection)
    root = bpy.data.objects.new("VFX_Placement", None)
    collection.objects.link(root)
    for obj in imported:
        for old in list(obj.users_collection): old.objects.unlink(obj)
        collection.objects.link(obj)
        if obj.parent not in imported:
            world = obj.matrix_world.copy()
            obj.parent = root
            obj.matrix_parent_inverse = Matrix.Identity(4)
            obj.matrix_basis = world
        if obj.type in {"CAMERA", "LIGHT"}:
            obj.hide_render = True
        else:
            obj.driver_add("hide_render").driver.expression = f"frame < {start} or frame >= {end}"
    root.parent = anchor
    root.matrix_parent_inverse = Matrix.Identity(4)
    root.location = location
    root.rotation_euler = [math.radians(x) for x in rotation]
    root.scale = scale
    scene.camera = camera
    scene.frame_set(start)
    output.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(output), relative_remap=True)
    report.update({"status": "scene_prepared_not_rendered", "blender_version": bpy.app.version_string,
        "base_scene": str(base_scene), "output_scene": str(output), "asset": str(asset),
        "camera": camera.name, "anchor": anchor.name, "placement_root": root.name,
        "imported_objects": sorted(o.name for o in imported), "scene_frame_interval": [start, end],
        "lighting": "retained_from_template_not_verified", "tracking": "provided_by_template_not_verified"})
    receipt.write_text(json.dumps(report, indent=2) + "\n")
    print("VFX_RESULT " + json.dumps(report))


if __name__ == "__main__":
    main()
