"""
Render the 2.5-minute Sudhawadi Corporate Brand Film (Cam_Walkthrough_Film) to 1080p MP4.
Usage:
    blender --background sudhawadi_warehouse.blend --python render_brand_film.py
"""
import os
import bpy

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(SCRIPT_DIR, "renders")
os.makedirs(OUT_DIR, exist_ok=True)

scene = bpy.context.scene
scene.camera = bpy.data.objects["Cam_Walkthrough_Film"]
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 16
scene.eevee.use_gtao = True
scene.eevee.gtao_distance = 1.4
scene.eevee.use_ssr = True
scene.eevee.use_bloom = True
scene.eevee.bloom_intensity = 0.04

scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.frame_start = 1
scene.frame_end = 3600
scene.render.fps = 24

scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.ffmpeg.constant_rate_factor = "HIGH"
scene.render.filepath = os.path.join(OUT_DIR, "Sudhawadi_Brand_Film.mp4")

bpy.ops.render.render(animation=True)
print("Saved brand film:", scene.render.filepath)
