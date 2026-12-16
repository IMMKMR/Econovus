"""High-detail renders of the six automotive part families: see-through pack at rest, deconstructed when open.
  blender -b -P families.py -- --key engine --frames 0,20,39 --res 960 --samples 32 --out test_fam
  blender -b -P families.py -- --key all --count 40 --res 1120 --samples 56 --out renders_light
Keys: torque door engine body axle bike. Convert with convert_families.py.
The parts are our own illustrative models, not a customer's product."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import families_kit
from families_kit import *
from families_parts import MODELS
import packs_auto
MODELS.update(packs_auto.AUTO)
try:
    import packs_exp
    MODELS.update(packs_exp.EXP)
except ImportError: packs_exp = None
import packs_solar
MODELS.update(packs_solar.SOLAR)

def world():
    """soft studio with a light-to-dark gradient, so metal has something to reflect"""
    w = bpy.context.scene.world; t = w.node_tree; n = t.nodes; bg = n["Background"]
    tc = n.new("ShaderNodeTexCoord"); sp = n.new("ShaderNodeSeparateXYZ"); mr = n.new("ShaderNodeMapRange"); rp = n.new("ShaderNodeValToRGB")
    mr.inputs["From Min"].default_value = -1
    e = rp.color_ramp.elements; e[0].color = (.1, .11, .1, 1); e[1].color = (.95, .97, .95, 1); e[0].position = .38; e[1].position = .8
    t.links.new(tc.outputs["Generated"], sp.inputs[0]); t.links.new(sp.outputs[2], mr.inputs[0]); t.links.new(mr.outputs[0], rp.inputs[0]); t.links.new(rp.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .62

def fill_light():
    """low, wide light from the camera side so dark castings keep their detail"""
    l = bpy.data.lights.new("front", "AREA"); l.energy = 70; l.size = 4.5; o = bpy.data.objects.new("front", l); link(o); o.location = (-3.2, -4.6, 1.9)
    o.rotation_euler = (Vector((0, 0, .5)) - o.location).to_track_quat("-Z", "Y").to_euler()

def frame(cam, pts, az, el, fill=.93, aspect=.75):
    """puts the camera so that all points just fit the picture"""
    a, e = rad(az), rad(el); v = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))); fw = -v
    right = fw.cross(Vector((0, 0, 1))).normalized(); up = right.cross(fw); tx = 18 / cam.data.lens; ty = tx * aspect
    c = sum(pts, Vector()) / len(pts); d = 6.0
    for _ in range(14):
        o = c + v * d; q = [(p - o) for p in pts]; X = [(p.dot(right) / p.dot(fw)) for p in q]; Y = [(p.dot(up) / p.dot(fw)) for p in q]
        c += right * ((max(X) + min(X)) / 2 * d) + up * ((max(Y) + min(Y)) / 2 * d)
        d *= max((max(X) - min(X)) / (2 * tx), (max(Y) - min(Y)) / (2 * ty)) / fill
    cam.location = c + v * d; cam.rotation_euler = fw.to_track_quat("-Z", "Y").to_euler()

def run_family(key):
    reset(); families_kit.FONT = None; families_kit.LOGO.clear(); ALPHA["front"].clear(); ALPHA["rear"].clear(); build_materials(); family_materials()
    packs_auto.extra(); packs_exp and packs_exp.extra(); packs_solar.extra()
    pieces = MODELS[key](); cam, _ = studio(); cam.constraints.clear(); world(); fill_light(); setup_render(RES, SAMPLES)
    bpy.context.scene.render.use_persistent_data = True; bpy.context.scene.cycles.adaptive_threshold = .035; bpy.context.scene.cycles.max_bounces = 6
    try: bpy.context.scene.cycles.denoiser = "OPTIX"
    except Exception: pass
    sc = bpy.context.scene; sc.render.resolution_y = int(RES * .75); sc.cycles.transparent_max_bounces = 24; cam.data.lens = 70
    out = os.path.join(OUT, f"fam-{key}-light"); os.makedirs(out, exist_ok=True)
    print("OBJECTS", key, len(bpy.data.objects), "FACES", sum(len(m.polygons) for m in bpy.data.meshes))
    for i in FRAMES:
        if os.path.exists(os.path.join(out, "f_%03d.png" % i)) and "--again" not in argv: continue      # carry on where it stopped
        f = i / max(1, COUNT - 1)
        for p in pieces: p.set(f)
        k = smooth(f / .7)
        for sock, boost in ALPHA["front"]: sock.default_value = min(1, (.1 + .85 * k) * boost)
        for sock, boost in ALPHA["rear"]: sock.default_value = min(1, (.2 + .8 * k) * boost)
        bpy.context.view_layer.update()
        pts = [o.matrix_world @ Vector(c) for p in pieces if not p.noframe for o in p.objs for c in o.bound_box]
        frame(cam, pts, -38 + 14 * f, 25 - 3 * f)
        sc.render.filepath = os.path.join(out, "f_%03d.png" % i); bpy.ops.render.render(write_still=True); print("rendered", key, i)

for k in (list(MODELS) if KEY == "all" else KEY.split(",")): run_family(k)
