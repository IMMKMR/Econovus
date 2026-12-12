"""High-detail renders of the seven solutions, used by the solution cards, explorer, product pages and home showcase.
  blender -b -P solutions_hd.py -- --key all --count 48 --res 1280 --samples 96 --light --out renders_hd     (transparent, for light sections)
  blender -b -P solutions_hd.py -- --key all --count 48 --res 1280 --samples 64 --out renders_hd             (dark studio)
Then: python convert_solutions.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import families_kit
from families_kit import *
from families_parts import MODELS
_fam = open(os.path.join(HERE, "families.py"), encoding="utf8").read()
exec(compile("def world" + _fam.split("def world", 1)[1].split("\ndef run_family")[0], "families.py", "exec"), globals())   # world, fill_light, frame
from solutions_parts import SOLUTIONS, extra_materials

def run_solution(key):
    reset(); families_kit.FONT = None; families_kit.LOGO.clear(); ALPHA["front"].clear(); ALPHA["rear"].clear(); ALPHA["film"] = []
    build_materials(); family_materials(); extra_materials()
    pieces, cfg = SOLUTIONS[key](); cam, _ = studio(); cam.constraints.clear(); fill_light()
    if LIGHT: world()
    else:
        w = bpy.context.scene.world.node_tree.nodes["Background"]; w.inputs[0].default_value = (.02, .03, .027, 1); w.inputs[1].default_value = 1
        bpy.data.lights["front"].energy = 110
    setup_render(min(RES, 1152) if LIGHT and "--full" not in argv else RES, SAMPLES if "--full" in argv else min(SAMPLES, 60 if LIGHT else 32)); sc = bpy.context.scene
    # speed: keep the scene on the card between frames, denoise on the card, stop sampling pixels that are already clean
    sc.render.use_persistent_data = True; sc.cycles.adaptive_threshold = .035; sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 3
    try: sc.cycles.denoiser = "OPTIX"
    except Exception as e: print("denoiser stays on the processor", e)
    sc.cycles.transparent_max_bounces = 24; cam.data.lens = 70
    out = os.path.join(OUT, key + ("-light" if LIGHT else "")); os.makedirs(out, exist_ok=True)
    print("OBJECTS", key, len(bpy.data.objects), "FACES", sum(len(m.polygons) for m in bpy.data.meshes))
    az, el = cfg.get("az", (-38, -22)), cfg.get("el", 25)
    for i in FRAMES:
        if os.path.exists(os.path.join(out, "f_%03d." % i + EXT)) and "--again" not in argv: continue      # carry on where it stopped
        f = max(0, min(1, (i / max(1, COUNT - 1) - .08) / .78))
        for p in pieces:
            if not getattr(p, "static", False): p.set(f)
        k = smooth(f / .7)
        for sock, boost in ALPHA["front"]: sock.default_value = min(1, (.1 + .85 * k) * boost)
        for sock, boost in ALPHA["rear"]: sock.default_value = min(1, (.2 + .8 * k) * boost)
        for sock in ALPHA["film"]: sock.default_value = .05 * (1 - smooth(f / .22))
        if "film" in cfg: cfg["film"].hide_render = f > .2
        bpy.context.view_layer.update()
        pts = [o.matrix_world @ Vector(c) for p in pieces if not p.noframe for o in p.objs for c in o.bound_box]
        frame(cam, pts, az[0] + (az[1] - az[0]) * i / max(1, COUNT - 1), el - 3 * f, .9 if LIGHT else .8, 9 / 16)
        sc.render.filepath = os.path.join(out, "f_%03d." % i + EXT); bpy.ops.render.render(write_still=True); print("rendered", key, i, flush=True)

for k in (list(SOLUTIONS) if KEY == "all" else KEY.split(",")): run_solution(k)
