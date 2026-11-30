import os
import bpy

OUT_DIR = r"d:\IK\Econovous\blender_sudhawadi\renders"
os.makedirs(OUT_DIR, exist_ok=True)

scene = bpy.context.scene
scene.camera = bpy.data.objects["Cam_Walkthrough_Film"]
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 24
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.image_settings.file_format = "PNG"

for fr in (1440, 2071, 2396, 2550):
    scene.frame_set(fr)
    scene.render.filepath = os.path.join(OUT_DIR, f"Walkthrough_F{fr}.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered frame", fr)
