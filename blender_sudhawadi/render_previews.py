import os
import bpy

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(SCRIPT_DIR, "renders")
os.makedirs(OUT_DIR, exist_ok=True)

scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 48
scene.eevee.use_gtao = True
scene.eevee.gtao_distance = 1.2
scene.eevee.use_ssr = True
scene.eevee.use_bloom = True
scene.eevee.bloom_intensity = 0.04
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.image_settings.file_format = "PNG"

cams_to_render = [
    "Cam_07_Shed1_Interior_Wide",
    "Cam_08_BHS_Machinery_Closeup",
    "Cam_11_Boiler_GlueKitchen",
    "Cam_12_NEPTEK_Flexo_Zone",
    "Cam_13_Shed3_Saifan_Line",
]

for cname in cams_to_render:
    cam = bpy.data.objects.get(cname)
    if cam:
        scene.camera = cam
        scene.render.filepath = os.path.join(OUT_DIR, f"{cname}.png")
        bpy.ops.render.render(write_still=True)
        print("Rendered", cname)
