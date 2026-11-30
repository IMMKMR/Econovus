"""
Render 3 high-detail Cycles raytraced stills with OpenImageDenoise so the user
can inspect real PBR textures, metallic reflections, skylight bounce & shadows.
"""
import os
import bpy

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(SCRIPT_DIR, "renders", "cycles_showcase")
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

# Use GPU if available (OPTIX / CUDA / HIP), else CPU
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

scene.render.resolution_x = 1600
scene.render.resolution_y = 900
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"

shots = [
    ("Cycles_01_Main_Entrance", "Cam_06_Main_Entrance_Approach"),
    ("Cycles_02_BHS_Corrugator", "Cam_08_BHS_Machinery_Closeup"),
    ("Cycles_03_Boiler_GlueKitchen", "Cam_11_Boiler_GlueKitchen"),
]

for fname, cname in shots:
    cam = bpy.data.objects.get(cname)
    if cam:
        scene.camera = cam
        out_path = os.path.join(OUT_DIR, f"{fname}.png")
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)
        print("RENDERED_CYCLES:", out_path)
