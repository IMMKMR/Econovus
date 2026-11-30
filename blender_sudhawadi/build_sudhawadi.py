"""
Master Blender Builder for Sudhawadi Industrial Warehouse (Khed, Maharashtra).
Run via CLI:
    blender --background --python d:\\IK\\Econovous\\blender_sudhawadi\\build_sudhawadi.py
Or open and Run Script inside Blender's Scripting workspace.
"""
import os
import sys
import json
import bpy

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from materials import build_material_library
from build_site import build_site
from build_architecture import (
    build_shed_1,
    build_shed_2,
    build_shed_3,
    build_shed_4,
    build_office_g1,
)
from build_shed1_interior import build_shed1_interior
from build_shed2_shed3_interior import build_shed2_interior, build_shed3_interior
from build_lighting_cameras import build_lighting_and_cameras


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def configure_render():
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 128
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    try:
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        scene.view_settings.view_transform = "Filmic"
    scene.view_settings.exposure = -0.55


def main():
    cad_json_path = os.path.join(SCRIPT_DIR, "cad_data.json")
    with open(cad_json_path, "r") as f:
        cad_data = json.load(f)

    clear_scene()
    configure_render()

    print("[1/6] Building PBR Material Library...")
    mats = build_material_library()

    print("[2/6] Building Site, Roads, Sudha River, Green Belt & Labour Housing...")
    build_site(cad_data, mats)

    print("[3/6] Building Sheds 1-4 & Office G+1 Architecture...")
    build_shed_1(cad_data, mats)
    build_shed_2(cad_data, mats)
    build_shed_3(cad_data, mats)
    build_shed_4(cad_data, mats)
    build_office_g1(cad_data, mats)

    print("[4/6] Building Shed 1 Factory Interior (BHS Eco Line, Converting, Racks, Labs)...")
    build_shed1_interior(cad_data, mats)

    print("[5/6] Building Shed 2 & Shed 3 Interiors (Boiler, 936T Reels, Metal & Wood Pallets)...")
    build_shed2_interior(cad_data, mats)
    build_shed3_interior(cad_data, mats)

    print("[6/6] Building Indian Daylight, High-Bay LEDs, 10 Cameras & Walkthrough Path...")
    build_lighting_and_cameras(mats)

    out_blend = os.path.join(SCRIPT_DIR, "sudhawadi_warehouse.blend")
    bpy.ops.wm.save_as_mainfile(filepath=out_blend)
    print(f"SUCCESS: Saved complete 3D warehouse scene to {out_blend}")


if __name__ == "__main__":
    main()
