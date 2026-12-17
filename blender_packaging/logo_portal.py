"""
ECONOVUS — Unified 90-Frame 3D Hero Travel -> Extruded Portal Sequence (Blender 3.6 Cycles)
  - Frames 0..18 (Hero -> 01 / INTRODUCTION Travel):
    Starts in the tilted 3D beveled Hero pose (-18°, +15°, -9°, depth=0.28) and rotates smoothly
    in raytraced 3D as it travels down into the clean front-facing rest pose in #purpose.
  - Frames 18..89 (01 / INTRODUCTION -> #engineering Portal):
    Tilts into deep 3D perspective, extrudes beveled 3D walls, plays across Econovus's brand
    gradients (#b6cf18 -> #578b1c -> #0d753d -> #1d9578 -> #1f74a8), and zooms 100% full-bleed
    into exact --grad-section-eng (#092f26 -> #0d753d -> #185b83).
"""
import bpy
import bmesh
import math
import os
import sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(n, d=None):
    return argv[argv.index(n) + 1] if n in argv else d

COUNT = int(arg("--count", 90))
TRAVEL_END = int(arg("--travel-end", 18))
FRAMES = [int(x) for x in arg("--frames").split(",")] if arg("--frames") else list(range(COUNT))
RES_X = int(arg("--res", 1280))
RES_Y = int(round(RES_X * 9 / 16))
SAMPLES = int(arg("--samples", 28))
OUT = os.path.abspath(arg("--out", "renders_portal"))
HERO_ONLY = "--hero" in argv

def srgb_to_lin_ch(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def hexc(h):
    h = h.lstrip("#")
    r, g, b = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    return (srgb_to_lin_ch(r), srgb_to_lin_ch(g), srgb_to_lin_ch(b))

def lerp(a, b, t):
    return a + (b - a) * t

def clamp(v, a=0.0, b=1.0):
    return max(a, min(b, v))

def smootherstep(t):
    c = clamp(t)
    return c * c * c * (c * (c * 6.0 - 15.0) + 10.0)

def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def build_gradient_material():
    m = bpy.data.materials.new("EconovusPortalGrad")
    m.use_nodes = True
    nt = m.node_tree
    nodes = nt.nodes
    links = nt.links
    nodes.clear()

    out = nodes.new("ShaderNodeOutputMaterial")
    mix_sh = nodes.new("ShaderNodeMixShader")
    mix_sh.inputs["Fac"].default_value = 0.0

    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.46
    bsdf.inputs["Metallic"].default_value = 0.04
    if "Specular" in bsdf.inputs:
        bsdf.inputs["Specular"].default_value = 0.22
    if "Clearcoat" in bsdf.inputs:
        bsdf.inputs["Clearcoat"].default_value = 0.14
    if "Clearcoat Roughness" in bsdf.inputs:
        bsdf.inputs["Clearcoat Roughness"].default_value = 0.28
    if "Emission Strength" in bsdf.inputs:
        bsdf.inputs["Emission Strength"].default_value = 0.18

    emit = nodes.new("ShaderNodeEmission")
    emit.inputs["Strength"].default_value = 1.0

    tc = nodes.new("ShaderNodeTexCoord")
    dot = nodes.new("ShaderNodeVectorMath")
    dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = (0.90, -0.42, 0.08)

    mr = nodes.new("ShaderNodeMapRange")
    mr.name = "GradRange"
    mr.inputs["From Min"].default_value = -1.46
    mr.inputs["From Max"].default_value = 1.46

    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "LINEAR"

    s0 = ramp.color_ramp.elements[0]
    s0.position = 0.0
    s0.color = (*hexc("#b6cf18"), 1.0)

    s4 = ramp.color_ramp.elements[1]
    s4.position = 1.0
    s4.color = (*hexc("#1f74a8"), 1.0)

    s1 = ramp.color_ramp.elements.new(0.24)
    s1.color = (*hexc("#578b1c"), 1.0)

    s2 = ramp.color_ramp.elements.new(0.50)
    s2.color = (*hexc("#0d753d"), 1.0)

    s3 = ramp.color_ramp.elements.new(0.76)
    s3.color = (*hexc("#1d9578"), 1.0)

    links.new(tc.outputs["Object"], dot.inputs[0])
    links.new(dot.outputs["Value"], mr.inputs["Value"])
    links.new(mr.outputs["Result"], ramp.inputs["Fac"])

    links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    if "Emission" in bsdf.inputs:
        links.new(ramp.outputs["Color"], bsdf.inputs["Emission"])
    elif "Emission Color" in bsdf.inputs:
        links.new(ramp.outputs["Color"], bsdf.inputs["Emission Color"])

    links.new(ramp.outputs["Color"], emit.inputs["Color"])
    links.new(bsdf.outputs["BSDF"], mix_sh.inputs[1])
    links.new(emit.outputs["Emission"], mix_sh.inputs[2])
    links.new(mix_sh.outputs["Shader"], out.inputs["Surface"])

    return m, {
        "dot": dot,
        "mr": mr,
        "ramp": ramp,
        "mix_sh": mix_sh,
        "bsdf": bsdf,
    }

def build_emblem_object(mat):
    S = 0.01
    cx, cy = 144.585, 131.705

    def to_xy(px, py):
        return ((px - cx) * S, (cy - py) * S)

    bm = bmesh.new()
    segs = 160
    top_v, bot_v = [], []
    rx, ry = 144.585 * S, 131.705 * S
    for i in range(segs):
        a = 2.0 * math.pi * i / segs
        x, y = rx * math.cos(a), ry * math.sin(a)
        top_v.append(bm.verts.new((x, y, 0.0)))
        bot_v.append(bm.verts.new((x, y, -1.0)))
    bm.faces.new(top_v)
    bm.faces.new(list(reversed(bot_v)))
    for i in range(segs):
        j = (i + 1) % segs
        bm.faces.new((top_v[i], top_v[j], bot_v[j], bot_v[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    me = bpy.data.meshes.new("EmblemBase")
    bm.to_mesh(me)
    bm.free()
    obj = bpy.data.objects.new("EconovusEmblem", me)
    bpy.context.scene.collection.objects.link(obj)

    cuts_svg = [
        [(-60.00, -60.20), (230.60, 91.20), (196.25, 110.30), (-60.00, -23.21)],
        [(138.75, 183.98), (340.00, 74.70), (340.00, 111.56), (138.75, 220.84)],
        [(62.00, 83.75), (97.00, 101.98), (97.00, 320.00), (62.00, 320.00)],
    ]

    cutters = []
    for idx, poly in enumerate(cuts_svg):
        cbm = bmesh.new()
        pts = [to_xy(px, py) for px, py in poly]
        tv = [cbm.verts.new((x, y, 0.5)) for x, y in pts]
        bv = [cbm.verts.new((x, y, -1.5)) for x, y in pts]
        cbm.faces.new(tv)
        cbm.faces.new(list(reversed(bv)))
        n = len(pts)
        for i in range(n):
            j = (i + 1) % n
            cbm.faces.new((tv[i], tv[j], bv[j], bv[i]))
        bmesh.ops.recalc_face_normals(cbm, faces=cbm.faces)
        cme = bpy.data.meshes.new(f"Cut_{idx}")
        cbm.to_mesh(cme)
        cbm.free()
        co = bpy.data.objects.new(f"Cut_{idx}", cme)
        bpy.context.scene.collection.objects.link(co)
        cutters.append(co)

        mod = obj.modifiers.new(f"Bool_{idx}", "BOOLEAN")
        mod.operation = "DIFFERENCE"
        mod.solver = "EXACT"
        mod.object = co

    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    baked = bpy.data.meshes.new_from_object(obj.evaluated_get(dg))
    obj.modifiers.clear()
    obj.data = baked

    for co in cutters:
        bpy.data.objects.remove(co, do_unlink=True)

    bev = obj.modifiers.new("Bevel", "BEVEL")
    bev.width = 0.018
    bev.segments = 3
    bev.limit_method = "ANGLE"
    bev.angle_limit = math.radians(35.0)

    obj.data.use_auto_smooth = True
    obj.data.auto_smooth_angle = math.radians(35.0)
    for p in obj.data.polygons:
        p.use_smooth = True
    obj.data.materials.append(mat)
    return obj

def setup_studio_and_render():
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.samples = SAMPLES
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.025
    sc.cycles.use_denoising = True
    sc.render.use_persistent_data = True

    used_optix = False
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        for dev_type in ("OPTIX", "CUDA"):
            try:
                prefs.compute_device_type = dev_type
                prefs.get_devices()
                gpus = [d for d in prefs.devices if d.type != "CPU"]
                if gpus:
                    for d in prefs.devices:
                        d.use = (d.type != "CPU")
                    used_optix = (dev_type == "OPTIX")
                    break
            except Exception:
                continue
        sc.cycles.device = "GPU"
    except Exception:
        pass

    if used_optix:
        try:
            sc.cycles.denoiser = "OPTIX"
        except Exception:
            pass

    sc.render.resolution_x = RES_X
    sc.render.resolution_y = RES_Y
    sc.render.resolution_percentage = 100
    sc.render.film_transparent = True
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    try:
        sc.view_settings.view_transform = "Standard"
    except Exception:
        pass
    sc.view_settings.look = "None"
    sc.view_settings.exposure = 0.06

    world = bpy.data.worlds.new("PortalWorld")
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.94, 0.96, 0.94, 1.0)
    bg.inputs["Strength"].default_value = 0.36
    sc.world = world

    def add_light(name, loc, target, energy, size):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy = energy
        ld.size = size
        lo = bpy.data.objects.new(name, ld)
        sc.collection.objects.link(lo)
        lo.location = loc
        lo.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        return lo

    add_light("KeyTop", (-0.6, 1.4, 6.8), (0.0, 0.0, 0.0), 235.0, 8.5)
    add_light("RimLeft", (-5.0, -2.2, 2.6), (0.0, 0.0, -0.5), 65.0, 5.5)
    add_light("FillFront", (0.8, -5.8, 1.5), (0.2, -0.5, -1.2), 55.0, 7.5)

    cam_d = bpy.data.cameras.new("PortalCam")
    cam_d.lens = 55.0
    cam_d.clip_start = 0.05
    cam_d.clip_end = 100.0
    cam = bpy.data.objects.new("PortalCam", cam_d)
    sc.collection.objects.link(cam)
    sc.camera = cam
    return sc, cam

def main():
    reset_scene()
    mat, ctrl = build_gradient_material()
    emblem = build_emblem_object(mat)
    sc, cam = setup_studio_and_render()

    A_STOPS = [
        (0.00, hexc("#b6cf18")),
        (0.24, hexc("#578b1c")),
        (0.50, hexc("#0d753d")),
        (0.76, hexc("#1d9578")),
        (1.00, hexc("#1f74a8")),
    ]

    B_STOPS = [
        (0.02, hexc("#76ab26")),
        (0.26, hexc("#156e35")),
        (0.50, hexc("#0d753d")),
        (0.74, hexc("#15746e")),
        (0.96, hexc("#185b83")),
    ]

    c_left = hexc("#092f26")
    c_mid = hexc("#0d753d")
    c_right = hexc("#185b83")
    c_q1 = tuple(lerp(c_left[k], c_mid[k], 0.5) for k in range(3))
    c_q3 = tuple(lerp(c_mid[k], c_right[k], 0.5) for k in range(3))
    C_STOPS = [
        (0.0817, c_left),
        (0.2812, c_q1),
        (0.4808, c_mid),
        (0.6779, c_q3),
        (0.8750, c_right),
    ]

    if HERO_ONLY:
        os.makedirs(OUT, exist_ok=True)
        els = ctrl["ramp"].color_ramp.elements
        for idx, (pos, col) in enumerate(A_STOPS):
            els[idx].position = pos
            els[idx].color = (*col, 1.0)
        ctrl["dot"].inputs[1].default_value = (0.88, -0.46, 0.15)
        ctrl["mr"].inputs["From Min"].default_value = -1.42
        ctrl["mr"].inputs["From Max"].default_value = 1.42
        emblem.scale = (1.0, 1.0, 0.28)
        emblem.rotation_euler = (math.radians(-18.0), math.radians(15.0), math.radians(-9.0))
        sc.render.resolution_x = 1024
        sc.render.resolution_y = 1024
        cam.location = (0.0, 0.0, 5.15)
        cam.rotation_euler = (0.0, 0.0, 0.0)
        sc.render.filepath = os.path.join(OUT, "emblem-3d.png")
        bpy.ops.render.render(write_still=True)
        print("Saved hero 3D emblem")
        return

    out_dir = os.path.join(OUT, "logo-portal")
    os.makedirs(out_dir, exist_ok=True)
    els = ctrl["ramp"].color_ramp.elements
    portal_span = max(1, (COUNT - 1) - TRAVEL_END)

    for i in FRAMES:
        if i <= TRAVEL_END:
            # Phase 0 (Hero -> 01 / INTRODUCTION Travel):
            # Smoothly rotates from tilted 3D Hero pose (-18°, +15°, -9°, depth=0.28)
            # into the landed front-facing #purpose pose (0°, 0°, 0°, depth=0.02)
            ut = smootherstep(i / max(1, TRAVEL_END))
            rx_deg = lerp(-18.0, 0.0, ut)
            ry_deg = lerp(15.0, 0.0, ut)
            rz_deg = lerp(-9.0, 0.0, ut)
            depth = lerp(0.28, 0.02, ut)

            emblem.scale = (1.0, 1.0, depth)
            emblem.rotation_euler = (math.radians(rx_deg), math.radians(ry_deg), math.radians(rz_deg))

            cam.location = (0.0, 0.34, 12.6)
            cam.rotation_euler = (0.0, 0.0, 0.0)

            ctrl["dot"].inputs[1].default_value = (lerp(0.88, 0.90, ut), lerp(-0.46, -0.42, ut), lerp(0.15, 0.08, ut))
            ctrl["mr"].inputs["From Min"].default_value = -1.46
            ctrl["mr"].inputs["From Max"].default_value = 1.46

            for idx, (pos, col) in enumerate(A_STOPS):
                els[idx].position = pos
                els[idx].color = (*col, 1.0)

            ctrl["mix_sh"].inputs["Fac"].default_value = 0.0
            sc.view_settings.exposure = 0.06
        else:
            # Phase 1 & 2 (Landed in 01 / INTRODUCTION -> 3D Extrusion -> Full-Bleed Portal Zoom)
            f = (i - TRAVEL_END) / portal_span

            e_tilt = smootherstep((f - 0.03) / 0.47)
            e_zoom = smootherstep((f - 0.44) / 0.44)

            depth = 0.02 + 0.92 * e_tilt + 3.56 * e_zoom
            xy_scale = 1.0 + 1.40 * (e_zoom ** 1.35)
            emblem.scale = (xy_scale, xy_scale, depth)

            pitch_deg = -48.0 * e_tilt - 34.0 * e_zoom
            emblem.rotation_euler = (math.radians(pitch_deg), 0.0, 0.0)

            cam_x = 0.75 * e_zoom
            cam_y = 0.34 * (1.0 - e_tilt) - 2.35 * e_zoom
            cam_z = 12.6 - 2.6 * e_tilt - 3.80 * e_zoom

            look_x = 0.75 * e_zoom
            look_y = 0.34 * (1.0 - e_tilt) - 2.35 * e_zoom
            look_z = -0.28 * e_tilt * (1.0 - e_zoom)

            cam.location = (cam_x, cam_y, cam_z)
            direction = Vector((look_x, look_y, look_z)) - Vector((cam_x, cam_y, cam_z))
            cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

            zf = smootherstep((f - 0.44) / 0.44)
            ctrl["dot"].inputs[1].default_value = (lerp(0.90, 1.00, zf), lerp(-0.42, 0.00, zf), lerp(0.08, 0.00, zf))
            ctrl["mr"].inputs["From Min"].default_value = lerp(-1.46, -0.1348, zf ** 1.25)
            ctrl["mr"].inputs["From Max"].default_value = lerp(1.46, 0.7596, zf ** 1.25)

            t_ab = smootherstep((f - 0.14) / 0.36)
            t_bc = smootherstep((f - 0.48) / 0.38)
            for idx in range(5):
                p_a, col_a = A_STOPS[idx]
                p_b, col_b = B_STOPS[idx]
                p_c, col_c = C_STOPS[idx]

                pos_abc = lerp(lerp(p_a, p_b, t_ab), p_c, t_bc)
                col_ab = tuple(lerp(col_a[k], col_b[k], t_ab) for k in range(3))
                col_abc = tuple(lerp(col_ab[k], col_c[k], t_bc) for k in range(3))

                els[idx].position = pos_abc
                els[idx].color = (*col_abc, 1.0)

            unlit_fac = smootherstep((f - 0.62) / 0.26)
            ctrl["mix_sh"].inputs["Fac"].default_value = unlit_fac
            sc.view_settings.exposure = lerp(0.06, 0.0, unlit_fac)

        sc.render.filepath = os.path.join(out_dir, f"f_{i:03d}.png")
        bpy.ops.render.render(write_still=True)
        print(f"rendered portal frame {i}/{COUNT-1}")

if __name__ == "__main__":
    main()
