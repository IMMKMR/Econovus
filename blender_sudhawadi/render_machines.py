"""
Render separate 1920x1080 Cycles OPTIX GPU showcase stills for every individual machine.
Outputs to: blender_sudhawadi/renders/machines/
"""
import os
import bpy
from mathutils import Vector

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(SCRIPT_DIR, "renders", "machines")
os.makedirs(OUT_DIR, exist_ok=True)

scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 48
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.03
scene.cycles.use_denoising = True
try:
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception:
    pass
scene.cycles.max_bounces = 6
scene.cycles.diffuse_bounces = 3
scene.cycles.glossy_bounces = 3

prefs = bpy.context.preferences.addons.get("cycles")
if prefs:
    cp = prefs.preferences
    for backend in ("OPTIX", "CUDA", "HIP", "ONEAPI"):
        try:
            cp.compute_device_type = backend
            cp.get_devices()
            if any(d.type != "CPU" for d in cp.devices):
                for d in cp.devices:
                    d.use = (d.type != "CPU")
                scene.cycles.device = "GPU"
                print("Using Cycles GPU backend:", backend)
                break
        except Exception:
            continue

scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"

# (filename, cam_loc, target_loc, lens_mm)
SHOTS = [
    ("01_BHS_2500_Corrugator_WetEnd",      (38.0,  19.5, 4.2), (54.0,  10.4, 2.5), 28.0),
    ("02_BHS_2500_Corrugator_DryEnd",      (105.5, 14.2, 3.6), (122.0, 10.4, 2.2), 26.0),
    ("03_YSFD_Flexo_Printer_Slotter",      (76.2,  48.8, 3.3), (84.2,  56.2, 2.1), 32.0),
    ("04_NEPTEK_Conveyor_System",          (95.5,  42.5, 4.2), (110.0, 46.5, 1.8), 28.0),
    ("05_Thermax_Combipac_Boiler",         (12.2, -12.2, 3.8), (21.5,  -6.1, 2.7), 26.0),
    ("06_Automatic_Starch_Glue_Kitchen",   (31.8, -12.6, 3.9), (40.2,  -6.1, 2.8), 26.0),
    ("07_Saifan_SF3202_Strip_Profile",     (98.2, -45.2, 2.7), (102.8, -49.9, 1.9), 36.0),
    ("08_Saifan_SF3202M_Strip_Machine",    (106.2,-45.4, 2.7), (110.8, -50.1, 1.9), 36.0),
    ("09_Saifan_SF3501_Plywood_Box_Press", (107.2,-33.2, 2.9), (112.1, -28.5, 2.3), 35.0),
    ("10_Saifan_SF3207_Chamfer_Machine",   (79.5, -45.5, 2.8), (83.3,  -50.0, 2.0), 38.0),
    ("11_Saifan_SF3301_Double_Hole",       (89.5, -45.0, 2.8), (93.4,  -49.4, 2.0), 38.0),
    ("12_Saifan_SF3204_Double_Buckle",     (72.5, -45.4, 2.8), (76.3,  -49.7, 2.0), 38.0),
]

cam_data = bpy.data.cameras.new("Temp_Machine_Showcase_Cam")
cam_data.clip_start = 0.2
cam_data.clip_end = 1000.0
cam_obj = bpy.data.objects.new("Temp_Machine_Showcase_Cam", cam_data)
scene.collection.objects.link(cam_obj)
scene.camera = cam_obj

for fname, cloc, tloc, lens in SHOTS:
    cam_obj.location = Vector(cloc)
    direction = Vector(tloc) - Vector(cloc)
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    cam_data.lens = lens
    out_path = os.path.join(OUT_DIR, f"{fname}.png")
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print("RENDERED_CYCLES:", out_path)
