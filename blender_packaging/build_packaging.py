"""
ECONOVUS — photoreal packaging sequences (Blender 3.6 / Cycles)

Usage (headless):
  blender -b -P build_packaging.py -- --key battery --frames 0,30,59 --res 960 --samples 48 --out renders
  blender -b -P build_packaging.py -- --key all --count 60 --res 1280 --samples 64 --out renders

Each product is modelled from the descriptions on econovus.co.in and renders a
sequence that goes: assembled -> exploded while the camera orbits. The website
scrubs that sequence with scroll (Exeron-style).
"""
import bpy, bmesh, math, sys, os
from mathutils import Vector, Euler

# ───────────────────────── args ─────────────────────────
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(n, d=None):
    return argv[argv.index(n) + 1] if n in argv else d
KEY = arg("--key", "battery")
COUNT = int(arg("--count", 60))
FRAMES = [int(x) for x in arg("--frames").split(",")] if arg("--frames") else list(range(COUNT))
RES = int(arg("--res", 1280))
SAMPLES = int(arg("--samples", 64))
FIT = float(arg("--fit", 6.1))
OUT = os.path.abspath(arg("--out", "renders"))
LIGHT = "--light" in argv          # transparent film + shadow-catcher floor, for ivory pages
NAME = arg("--name")                # output folder name override
EXT = "png" if LIGHT else "jpg"
KEYS = ["battery", "heavy", "returnable", "design", "expendable", "ckd", "onsite"]
KEYS_EXTRA = ["board", "container", "pallets"]

# ───────────────────────── helpers ─────────────────────────
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for c in list(bpy.data.collections):
        bpy.data.collections.remove(c)

def principled(name, base, rough=.5, metal=0, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True
    n = m.node_tree.nodes; b = n["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    for k, v in kw.items():
        k = k.replace("_", " ")
        if k in b.inputs:
            b.inputs[k].default_value = (*v, 1) if isinstance(v, tuple) else v
    return m

def hexc(h):
    h = h.lstrip("#"); r, g, bl = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c ** 2.2
    return (f(r), f(g), f(bl))

def kraft(name="kraft", tone="#c79c6c", dark="#a97f52", flute=140, bump=.25):
    m = principled(name, hexc(tone), .88)
    t = m.node_tree; n = t.nodes; l = t.links; b = n["Principled BSDF"]
    tc = n.new("ShaderNodeTexCoord")
    noise = n.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 90; noise.inputs["Detail"].default_value = 8
    ramp = n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (*hexc(dark), 1); ramp.color_ramp.elements[1].color = (*hexc(tone), 1)
    wave = n.new("ShaderNodeTexWave"); wave.wave_type = "BANDS"; wave.inputs["Scale"].default_value = flute
    wave.inputs["Distortion"].default_value = 1.2; wave.inputs["Detail"].default_value = 3
    bm = n.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = bump
    l.new(tc.outputs["Object"], noise.inputs["Vector"]); l.new(noise.outputs["Fac"], ramp.inputs["Fac"]); l.new(ramp.outputs["Color"], b.inputs["Base Color"])
    l.new(tc.outputs["Object"], wave.inputs["Vector"]); l.new(wave.outputs["Fac"], bm.inputs["Height"]); l.new(bm.outputs["Normal"], b.inputs["Normal"])
    return m

def emissive(name, col, strength=6):
    m = bpy.data.materials.new(name); m.use_nodes = True
    n = m.node_tree.nodes; n.clear()
    e = n.new("ShaderNodeEmission"); e.inputs["Color"].default_value = (*hexc(col), 1); e.inputs["Strength"].default_value = strength
    o = n.new("ShaderNodeOutputMaterial"); m.node_tree.links.new(e.outputs[0], o.inputs[0]); return m

M = {}
def build_materials():
    M["kraft"] = kraft()
    M["kraft2"] = kraft("kraft2", "#b98d5f", "#9a7048", 110)
    M["paper"] = kraft("paper", "#cdb996", "#b9a47f", 60, .1)
    M["wood"] = principled("wood", hexc("#b88a58"), .7)
    M["foam"] = principled("foam", hexc("#eef0ea"), .95)
    M["dark"] = principled("dark", hexc("#14181b"), .35, .6)
    M["metal"] = principled("metal", hexc("#b4bcc4"), .28, 1)
    M["steel"] = principled("steel", hexc("#6c757d"), .38, 1)
    M["green"] = principled("green", hexc("#1f8a35"), .32, 0, Clearcoat=.6)
    M["deepgreen"] = principled("deepgreen", hexc("#0d4f20"), .4)
    M["white"] = principled("white", hexc("#f2f3ee"), .6)
    M["strap"] = principled("strap", hexc("#0c0e10"), .3)
    M["lime"] = emissive("lime", "#c8e030", 1.6)
    M["limesolid"] = principled("limesolid", hexc("#a4bb12"), .35)
    M["teal"] = emissive("teal", "#1d9578", 1.8)
    M["text"] = principled("text", hexc("#1b5a22"), .5)
    M["glass"] = principled("glass", (1, 1, 1), .06, 0, Transmission=1, IOR=1.45)
    M["wrap"] = principled("wrap", (1, 1, 1), .04, 0, Alpha=.09, IOR=1.3)
    M["wincar"] = principled("wincar", hexc("#04080b"), .08, .2, Clearcoat=1)
    M["car"] = principled("car", hexc("#1b6fc4"), .2, .55, Clearcoat=1, Clearcoat_Roughness=.05)
    M["tyre"] = principled("tyre", hexc("#101214"), .85)
    M["container"] = principled("container", hexc("#1a7a52"), .5, .4)
    cm = M["container"]; t = cm.node_tree; b = t.nodes["Principled BSDF"]
    tc = t.nodes.new("ShaderNodeTexCoord"); w = t.nodes.new("ShaderNodeTexWave"); w.wave_type = "BANDS"; w.inputs["Scale"].default_value = 26; w.inputs["Distortion"].default_value = 0
    bm = t.nodes.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = .9
    t.links.new(tc.outputs["Object"], w.inputs["Vector"]); t.links.new(w.outputs["Fac"], bm.inputs["Height"]); t.links.new(bm.outputs["Normal"], b.inputs["Normal"])
    M["hazard"] = principled("hazard", hexc("#f4f4f0"), .5)

def link(o):
    bpy.context.scene.collection.objects.link(o); return o

def box(sx, sy, sz, loc, mat, bevel=.006, rot=(0, 0, 0), name="box"):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co.x *= sx; v.co.y *= sy; v.co.z *= sz
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); link(o); o.location = loc; o.rotation_euler = rot
    o.data.materials.append(mat)
    if bevel:
        m = o.modifiers.new("bv", "BEVEL"); m.width = min(bevel, min(sx, sy, sz) / 2.2); m.segments = 3; m.limit_method = "ANGLE"
    for p in me.polygons: p.use_smooth = False
    return o

def cyl(r, h, loc, mat, axis="z", segs=48, r2=None, bevel=0):
    me = bpy.data.meshes.new("cyl"); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=r, radius2=(r if r2 is None else r2), depth=h)
    bm.to_mesh(me); bm.free()
    me.use_auto_smooth = True; me.auto_smooth_angle = math.radians(40)
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new("cyl", me); link(o); o.location = loc
    if axis == "x": o.rotation_euler = (0, math.radians(90), 0)
    if axis == "y": o.rotation_euler = (math.radians(90), 0, 0)
    o.data.materials.append(mat)
    if bevel:
        m = o.modifiers.new("bv", "BEVEL"); m.width = bevel; m.segments = 2; m.limit_method = "ANGLE"
    return o

FONT = None
def text(s, loc, rot, size, mat, extrude=.0012, align="LEFT"):
    global FONT
    bpy.ops.object.text_add(location=loc, rotation=rot)
    o = bpy.context.object
    o.data.body = s; o.data.size = size; o.data.extrude = extrude; o.data.align_x = align
    if FONT is None:
        for f in ("C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"):
            if os.path.exists(f): FONT = bpy.data.fonts.load(f); break
    if FONT: o.data.font = FONT
    o.data.materials.append(mat)
    return o

def brand(loc, rot, size=.09):
    t = text("econovus", loc, rot, size, M["text"])
    return [t]

class Part:
    def __init__(self, label, explode):
        self.label = label; self.explode = Vector(explode)
        self.root = bpy.data.objects.new("part_" + label, None); link(self.root)
        self.objs = []; self.noframe = False; self.delay = 0.0; self.span = 1.0; self.mode = "explode"
    def add(self, *objs):
        for o in objs:
            o.parent = self.root; self.objs.append(o)
        return self
    def add_list(self, lst):
        return self.add(*lst)

def pallet(kind="paper", L=1.2, W=1.0):
    objs = []
    mat = M["paper"] if kind == "paper" else M["wood"]
    for i in range(5):
        objs.append(box(L, .15, .02, (0, -W / 2 + .1 + i * (W - .2) / 4, .13), mat, .004))
    for i in range(3):
        for j in range(3):
            objs.append(box(.14, .14, .1, (-L / 2 + .12 + i * (L - .24) / 2, -W / 2 + .1 + j * (W - .2) / 2, .07), M["kraft2"] if kind == "paper" else mat, .008))
    for i in range(3):
        objs.append(box(L, .14, .016, (0, -W / 2 + .1 + i * (W - .2) / 2, .012), mat, .004))
    return objs

def open_box(L, W, H, t, z0, mat, open_top=True):
    o = [box(L, W, t, (0, 0, z0 + t / 2), mat, .004)]
    o += [box(L, t, H, (0, W / 2 - t / 2, z0 + H / 2), mat, .004), box(L, t, H, (0, -W / 2 + t / 2, z0 + H / 2), mat, .004)]
    o += [box(t, W - 2 * t, H, (L / 2 - t / 2, 0, z0 + H / 2), mat, .004), box(t, W - 2 * t, H, (-L / 2 + t / 2, 0, z0 + H / 2), mat, .004)]
    return o

def lid_box(L, W, H, t, z0, mat):
    o = [box(L, W, t, (0, 0, z0 + H - t / 2), mat, .004)]
    o += [box(L, t, H - t, (0, W / 2 - t / 2, z0 + (H - t) / 2), mat, .004), box(L, t, H - t, (0, -W / 2 + t / 2, z0 + (H - t) / 2), mat, .004)]
    o += [box(t, W - 2 * t, H - t, (L / 2 - t / 2, 0, z0 + (H - t) / 2), mat, .004), box(t, W - 2 * t, H - t, (-L / 2 + t / 2, 0, z0 + (H - t) / 2), mat, .004)]
    return o

def strap(x, z0, h, depth, mat=None):
    mat = mat or M["strap"]
    return [box(.03, depth + .01, .006, (x, 0, z0 + h), mat, .002), box(.03, .006, h, (x, depth / 2 + .004, z0 + h / 2), mat, .002), box(.03, .006, h, (x, -depth / 2 - .004, z0 + h / 2), mat, .002)]

def hazard_label(loc, rot, w=.26):
    o = [box(w, .004, w * .7, loc, M["white"], .001, rot)]
    d = box(w * .55, .005, w * .55, loc, M["hazard"], .001, (rot[0], rot[1] + math.radians(45), rot[2]))
    return o

# ───────────────────────── products ─────────────────────────
def p_battery():
    parts = []
    parts.append(Part("ESP paper pallet", (0, 0, -.26)).add_list(pallet("paper")))
    parts.append(Part("Corrugated tray", (0, 0, .06)).add_list(open_box(1.16, .96, .36, .018, .15, M["kraft"])))
    foam = [box(1.0, .8, .09, (0, 0, .2), M["foam"], .015)]
    for sx in (-1, 1):
        for sy in (-1, 1): foam.append(box(.16, .16, .26, (sx * .43, sy * .33, .33), M["foam"], .02))
    parts.append(Part("Foam cradle", (0, 0, .42)).add_list(foam))
    bat = [box(.8, .6, .26, (0, 0, .39), M["dark"], .03), box(.81, .61, .035, (0, 0, .47), M["limesolid"], .01),
           cyl(.025, .05, (-.2, 0, .55), M["metal"]), cyl(.025, .05, (.2, 0, .55), M["metal"]),
           box(.28, .004, .12, (0, -.305, .39), M["white"], .001), box(.14, .005, .14, (0, -.307, .39), M["hazard"], .001, (0, math.radians(45), 0))]
    parts.append(Part("Battery pack", (0, 0, .9)).add_list(bat))
    lid = lid_box(1.2, 1.0, .3, .018, .52, M["kraft"]) + brand((-.28, -.51, .68), (math.radians(90), 0, 0), .1)
    parts.append(Part("Telescopic lid", (0, 0, 1.4)).add_list(lid))
    st = strap(-.28, .15, .66, 1.0) + strap(.28, .15, .66, 1.0)
    parts.append(Part("PET strapping", (0, 0, 1.75)).add_list(st))
    return parts, dict(dist=4.3, tz=.55, az=(-42, 18), el=19)

def p_heavy():
    parts = []
    parts.append(Part("Heavy-duty base", (0, 0, -.28)).add_list(pallet("paper", 1.3, .9)))
    eng = [box(.7, .38, .3, (0, 0, .36), M["steel"], .04)]
    for i in range(4): eng.append(box(.12, .24, .13, (-.25 + i * .165, 0, .6), M["metal"], .02))
    eng += [cyl(.14, .07, (.42, 0, .36), M["dark"], "x"), cyl(.035, .64, (0, .2, .46), M["metal"], "x"), cyl(.05, .3, (-.2, -.15, .22), M["steel"], "y")]
    parts.append(Part("Engine assembly", (0, 0, .85)).add_list(eng))
    H = .8; z = .15 + H / 2
    parts.append(Part("AAA wall panels", (0, .55, 0)).add_list([box(1.3, .04, H, (0, .45, z), M["kraft"], .003)] + brand((-.3, .47, z - .05), (math.radians(90), 0, math.radians(180)), .09)))
    parts.append(Part("AAA wall panels", (0, -.55, 0)).add_list([box(1.3, .04, H, (0, -.45, z), M["kraft"], .003)] + brand((.35, -.47, z - .05), (math.radians(90), 0, 0), .09)))
    parts.append(Part("AAA wall panels", (.6, 0, 0)).add_list([box(.04, .86, H, (.63, 0, z), M["kraft2"], .003)]))
    parts.append(Part("AAA wall panels", (-.6, 0, 0)).add_list([box(.04, .86, H, (-.63, 0, z), M["kraft2"], .003)]))
    fr = [box(1.38, .08, .05, (0, .45, .15 + H + .025), M["kraft2"], .004), box(1.38, .08, .05, (0, -.45, .15 + H + .025), M["kraft2"], .004), box(.08, .9, .05, (.65, 0, .15 + H + .025), M["kraft2"], .004), box(.08, .9, .05, (-.65, 0, .15 + H + .025), M["kraft2"], .004)]
    parts.append(Part("Top frame", (0, 0, 1.1)).add_list(fr))
    parts.append(Part("Cover", (0, 0, 1.5)).add_list([box(1.4, .98, .04, (0, 0, .15 + H + .07), M["kraft"], .004)]))
    parts.append(Part("Steel banding", (0, 0, 1.9)).add_list(strap(-.4, .13, H + .02, .96, M["steel"]) + strap(.4, .13, H + .02, .96, M["steel"])))
    return parts, dict(dist=4.6, tz=.7, az=(-38, 22), el=20)

def p_returnable():
    parts = []
    parts.append(Part("Base platform", (0, 0, -.22)).add_list([box(1.2, 1.0, .12, (0, 0, .06), M["deepgreen"], .02)]))
    H = .62; z = .12 + H / 2
    parts.append(Part("Folding walls", (0, 0, .05)).add_list([box(1.2, .035, H, (0, .485, z), M["green"], .008), box(1.2, .035, H, (0, -.485, z), M["green"], .008), box(.035, .93, H, (.585, 0, z), M["green"], .008), box(.035, .93, H, (-.585, 0, z), M["green"], .008)]))
    div = [box(.02, .93, .5, (-.2, 0, z - .03), M["white"], .003), box(.02, .93, .5, (.2, 0, z - .03), M["white"], .003), box(1.15, .02, .5, (0, 0, z - .03), M["white"], .003)]
    parts.append(Part("Dividers", (0, 0, .35)).add_list(div))
    items = []
    for a in (-.4, 0, .4):
        for b in (-.24, .24):
            items += [cyl(.075, .5, (a, b, .38), M["metal"]), cyl(.1, .04, (a, b, .6), M["steel"])]
    parts.append(Part("Part cradles", (0, 0, .75)).add_list(items))
    parts.append(Part("Lid", (0, 0, 1.15)).add_list([box(1.24, 1.04, .04, (0, 0, .12 + H + .02), M["green"], .01)]))
    bpy.ops.mesh.primitive_torus_add(major_radius=.34, minor_radius=.018, location=(0, 0, 1.55), major_segments=64, minor_segments=12)
    tor = bpy.context.object; tor.data.materials.append(M["lime"]); tor.rotation_euler = (0, 0, 0)
    bpy.ops.mesh.primitive_cone_add(radius1=.07, depth=.14, location=(.34, 0, 1.55)); cone = bpy.context.object; cone.data.materials.append(M["lime"]); cone.rotation_euler = (math.radians(90), 0, math.radians(0))
    parts.append(Part("Return loop", (0, 0, .3)).add(tor, cone))
    return parts, dict(dist=4.4, tz=.7, az=(-40, 20), el=21)

def p_design():
    parts = []
    gear = [box(.7, .46, .36, (0, 0, .3), M["steel"], .05), cyl(.17, .18, (0, -.3, .3), M["metal"], "y"), cyl(.1, .24, (-.42, 0, .3), M["dark"], "x"), cyl(.13, .05, (0, .26, .3), M["metal"], "y")]
    parts.append(Part("Product model", (0, 0, .15)).add_list(gear))
    # wireframe envelope
    sh = box(1.2, .9, .74, (0, 0, .4), M["lime"], 0)
    wf = sh.modifiers.new("wf", "WIREFRAME"); wf.thickness = .006; wf.use_replace = True
    parts.append(Part("Packaging envelope", (0, 0, .55)).add(sh))
    dims = []
    def dim(a, b, label, tpos, rot):
        d = Vector(b) - Vector(a); L = d.length; mid = (Vector(a) + Vector(b)) / 2
        c = cyl(.004, L, mid, M["lime"], "z", 8)
        c.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        e1 = bpy.ops.mesh.primitive_uv_sphere_add(radius=.02, location=a); s1 = bpy.context.object; s1.data.materials.append(M["lime"])
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.02, location=b); s2 = bpy.context.object; s2.data.materials.append(M["lime"])
        t = text(label, tpos, rot, .07, M["lime"], .002, "CENTER")
        dims.extend([c, s1, s2, t])
    dim((-.6, -.6, .0), (.6, -.6, .0), "1200 mm", (0, -.62, .06), (math.radians(90), 0, 0))
    dim((.72, -.45, 0), (.72, -.45, .74 + .03), "740 mm", (.78, -.45, .4), (math.radians(90), 0, math.radians(90)))
    dim((.7, -.45, 0), (.7, .45, 0), "900 mm", (.76, 0, .05), (math.radians(90), 0, math.radians(90)))
    parts.append(Part("Dimension lines", (0, -.2, .1)).add_list(dims))
    grid = []
    for i in range(-6, 7):
        grid.append(box(.004, 3.2, .004, (i * .25, 0, .003), M["teal"], 0)); grid.append(box(3.2, .004, .004, (0, i * .25, .003), M["teal"], 0))
    gp = Part("Blueprint grid", (0, 0, -.05)).add_list(grid); gp.noframe = True; parts.append(gp)
    bpy.ops.mesh.primitive_torus_add(major_radius=.55, minor_radius=.006, location=(0, 0, .01)); r = bpy.context.object; r.data.materials.append(M["lime"])
    parts.append(Part("Validation target", (0, 0, .9)).add(r))
    return parts, dict(dist=3.9, tz=.35, az=(-45, 15), el=26, floor_dark=True)

def p_expendable():
    parts = []
    parts.append(Part("ESP paper pallet", (0, 0, -.28)).add_list(pallet("paper", 1.1, .95)))
    cart = [box(1.0, .8, .7, (0, 0, .5), M["kraft"], .008)] + brand((-.28, -.405, .5), (math.radians(90), 0, 0), .1)
    cart.append(box(.2, .004, .14, (.3, -.402, .35), M["white"], .001))
    parts.append(Part("Product carton", (0, 0, .35)).add_list(cart))
    prot = [box(.05, .05, .74, (sx * .51, sy * .41, .5), M["foam"], .006) for sx in (-1, 1) for sy in (-1, 1)]
    parts.append(Part("Edge protectors", (0, 0, .0)).add_list(prot))
    parts.append(Part("Top cap", (0, 0, .75)).add_list([box(1.04, .84, .035, (0, 0, .87), M["kraft2"], .006)]))
    parts.append(Part("Stretch wrap", (0, 0, 1.1)).add_list([box(1.1, .88, .86, (0, 0, .58), M["wrap"], .02)]))
    return parts, dict(dist=4.0, tz=.55, az=(-40, 20), el=20)

def p_ckd():
    parts = []
    parts.append(Part("Base pallet", (0, 0, -.28)).add_list(pallet("paper", 2.0, .95)))
    body = [box(1.7, .75, .26, (0, 0, .36), M["car"], .1), box(1.1, .7, .14, (.08, 0, .52), M["car"], .06)]
    parts.append(Part("Vehicle body", (0, 0, .55)).add_list(body))
    roof = [box(.86, .68, .3, (-.06, 0, .7), M["car"], .13), box(.88, .69, .14, (-.06, 0, .71), M["wincar"], .06)]
    parts.append(Part("Roof module", (0, 0, 1.05)).add_list(roof))
    wh = []
    for x in (-.55, .55):
        for y in (-.36, .36):
            wh += [cyl(.18, .14, (x, y, .3), M["tyre"], "y"), cyl(.1, .15, (x, y, .3), M["metal"], "y")]
    parts.append(Part("Wheel set", (0, 0, -.05)).add_list(wh))
    cage = []
    for sx in (-1, 1):
        for sy in (-1, 1): cage.append(box(.05, .05, .86, (sx * .97, sy * .44, .58), M["kraft2"], .005))
    for sy in (-1, 1): cage.append(box(2.0, .05, .05, (0, sy * .44, 1.03), M["kraft2"], .005)); cage.append(box(1.92, .03, .22, (0, sy * .46, .3), M["kraft"], .004))
    for sx in (-1, 1): cage.append(box(.05, .88, .05, (sx * .97, 0, 1.03), M["kraft2"], .005))
    cage += brand((-.7, -.49, .3), (math.radians(90), 0, 0), .09)
    parts.append(Part("Corrugated cage", (0, 0, 0)).add_list(cage))
    parts.append(Part("Strapping", (0, 0, 1.6)).add_list(strap(-.5, .14, .92, .96) + strap(.5, .14, .92, .96)))
    return parts, dict(dist=5.4, tz=.55, az=(-38, 25), el=20)

def p_onsite():
    parts = []
    L, W, H = 2.2, .95, .95
    shell = [box(L, W, .04, (0, 0, .02), M["container"], .006), box(L, .04, H, (0, W / 2, H / 2), M["container"], .006), box(.04, W, H, (-L / 2, 0, H / 2), M["container"], .006)]
    parts.append(Part("Shipping container", (-.35, .25, 0)).add_list(shell))
    parts.append(Part("Container roof", (-.2, 0, 1.0)).add_list([box(L, W, .04, (0, 0, H), M["container"], .006)]))
    parts.append(Part("Container doors", (.9, .3, 0)).add_list([box(.03, W / 2, H, (L / 2, W / 4, H / 2), M["container"], .006), box(.03, W / 2, H, (L / 2, -W / 4, H / 2), M["container"], .006)]))
    loaded = []
    for i in range(3):
        for o in pallet("paper", .8, .8): o.location.x += -.7 + i * .62; o.location.z += .04; loaded.append(o)
        loaded.append(box(.62, .66, .5, (-.7 + i * .62, 0, .45), M["kraft"], .006))
        loaded.extend(brand((-.7 + i * .62 - .25, -.335, .44), (math.radians(90), 0, 0), .05))
    parts.append(Part("Loaded pallets", (0, 0, .7)).add_list(loaded))
    st = [box(.9, .5, .035, (1.3, -.9, .72), M["metal"], .006)] + [box(.04, .04, .72, (1.3 + sx * .4, -.9 + sy * .2, .36), M["steel"], .004) for sx in (-1, 1) for sy in (-1, 1)]
    st.append(box(.3, .22, .16, (1.15, -.9, .82), M["kraft"], .006))
    parts.append(Part("Packing station", (.1, -.3, 0)).add_list(st))
    ct = []
    for i in range(6): ct.append(box(.34, .28, .24, (1.7 - (i % 3) * .36 + .1, .85, .13 + (i // 3) * .25), M["kraft2"], .005))
    parts.append(Part("Finished cartons", (.3, .2, .6)).add_list(ct))
    jack = [box(.22, .75, .035, (-1.5, -.95, .05), M["limesolid"], .006), box(.05, .05, .6, (-1.5, -.65, .35), M["limesolid"], .006), box(.22, .04, .04, (-1.5, -.65, .68), M["dark"], .004)]
    parts.append(Part("Pallet jack", (-.2, -.3, 0)).add_list(jack))
    return parts, dict(dist=6.4, tz=.45, az=(-40, 25), el=24)


def flute_obj(L, W, amp, wl, th, mat):
    me = bpy.data.meshes.new("flute"); bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=240, y_segments=1, size=.5)
    for v in bm.verts:
        v.co.x *= L * 2; v.co.y *= W * 2; v.co.z = amp * math.sin(v.co.x / wl * 2 * math.pi)
    bm.to_mesh(me); bm.free()
    for pl in me.polygons: pl.use_smooth = True
    o = bpy.data.objects.new("flute", me); link(o); o.data.materials.append(mat)
    m = o.modifiers.new("sol", "SOLIDIFY"); m.thickness = th
    return o

def p_board():
    parts = []
    L, W = 1.5, 1.0
    for i in range(7):
        z = .04 + i * .045
        if i % 2 == 0:
            o = box(L, W, .012, (0, 0, z), M["kraft"], .002); lab = "Liner %d" % (i // 2 + 1)
        else:
            o = flute_obj(L, W, .018, .075, .006, M["kraft2"]); o.location = (0, 0, z); lab = "Flute %d" % ((i + 1) // 2)
        parts.append(Part(lab, (0, 0, (i - 3) * .17)).add(o))
    return parts, dict(az=(-35, 25), el=22, fit=5.6)

def p_container():
    parts = []
    L, W, H = 2.4, .95, .95
    fr = [box(L, .018, .018, (0, sy * W / 2, H), M["steel"], .002) for sy in (-1, 1)] + [box(L, .018, .018, (0, sy * W / 2, .02), M["steel"], .002) for sy in (-1, 1)]
    fr += [box(.018, .018, H, (sx * L / 2, sy * W / 2, H / 2), M["steel"], .002) for sx in (-1, 1) for sy in (-1, 1)]
    fr += [box(.018, W, .018, (sx * L / 2, 0, H), M["steel"], .002) for sx in (-1, 1)] + [box(.018, W, .018, (sx * L / 2, 0, .02), M["steel"], .002) for sx in (-1, 1)]
    fl = box(L, W, .03, (0, 0, .015), M["container"], .003)
    st = Part("Container", (0, 0, 0)).add_list(fr + [fl]); parts.append(st)
    # 6 x 2 x 3 carton grid; fill order: bottom layer first, front to back
    bw, bd, bh = .39, .46, .3
    n = 0; tot = 6 * 2 * 3
    for z in range(3):
        for x in range(6):
            for y in range(2):
                pt = Part("Carton", (0, 0, 1.8)); pt.mode = "fill"
                c = box(bw - .015, bd - .015, bh - .015, (-L / 2 + bw / 2 + x * bw + .01, -W / 2 + bd / 2 + y * bd + .01, .03 + bh / 2 + z * bh), M["kraft"] if (x + y + z) % 2 else M["kraft2"], .006)
                pt.add(c)
                if (x + y + z) % 3 == 0: pt.add_list(brand((-L / 2 + bw / 2 + x * bw - .12, -W / 2 + .004 if y == 0 else 0, .03 + bh / 2 + z * bh - .03), (math.radians(90), 0, 0), .045) if y == 0 else [])
                pt.delay = .88 * n / tot; pt.span = .14; n += 1
                parts.append(pt)
    return parts, dict(az=(-50, 35), el=20, center=(0, 0, .5), radius=1.7)

def p_pallets():
    parts = []
    for side, kind, mat in ((-1, "wood", M["wood"]), (1, "paper", M["paper"])):
        pa = Part("Wooden pallet" if kind == "wood" else "ESP paper pallet", (0, 0, 0))
        objs = pallet(kind, 1.1, .95)
        for o in objs: o.location.x += side * .85
        parts.append(pa.add_list(objs))
        ld = Part("Load", (0, 0, .75)); c = box(1.0, .85, .6, (side * .85, 0, .45), M["kraft"], .008)
        ld.add_list([c] + brand((side * .85 - .28, -.43, .45), (math.radians(90), 0, 0), .09)); parts.append(ld)
    return parts, dict(az=(-30, 30), el=19, fit=6.4)

def p_fold():
    """Hero: a flat RSC die-cut blank folds itself into a taped, branded box."""
    L, W, H, T = 1.0, .75, .6, .012
    D = W / 2
    M["tape"] = principled("tape", hexc("#b88a50"), .38, 0, Clearcoat=.15)
    base = box(L, W, T, (0, 0, T / 2), M["kraft"], .002)
    hinges = []   # (empty, axis, sign, phase)

    def hinge(par, loc):
        e = bpy.data.objects.new("hinge", None); link(e)
        if par: e.parent = par
        e.location = loc; return e

    def panel(par, loc, axis, s, length, width, mat, phase):
        h = hinge(par, loc)
        o = box(width, length, T, (0, s * length / 2, T / 2), mat, .002) if axis == "y" else box(length, width, T, (s * length / 2, 0, T / 2), mat, .002)
        o.parent = h; hinges.append((h, axis, s, phase)); return h

    walls = {}
    walls["front"] = panel(None, (0, -W / 2, 0), "y", -1, H, L, M["kraft"], (.08, .34))
    walls["back"] = panel(None, (0, W / 2, 0), "y", 1, H, L, M["kraft"], (.13, .39))
    walls["right"] = panel(None, (L / 2, 0, 0), "x", 1, H, W - 2 * T, M["kraft2"], (.18, .44))
    walls["left"] = panel(None, (-L / 2, 0, 0), "x", -1, H, W - 2 * T, M["kraft2"], (.22, .47))
    # minor flaps on short walls first, then majors on top
    panel(walls["right"], (H, 0, 0), "x", 1, D - T, W - 2 * T, M["kraft2"], (.47, .58))
    panel(walls["left"], (-H, 0, 0), "x", -1, D - T, W - 2 * T, M["kraft2"], (.5, .61))
    panel(walls["front"], (0, -(H + T), 0), "y", -1, D, L, M["kraft"], (.6, .72))
    panel(walls["back"], (0, H + T, 0), "y", 1, D, L, M["kraft"], (.64, .76))
    # print on the outer face of the front wall (faces the floor while flat)
    for s, y, sz in (("econovus", -.52, .12), ("carbon-neutral packaging", -.36, .045)):
        tx = text(s, (0, 0, 0), (0, 0, 0), sz, M["text"], .0008, "CENTER")
        tx.parent = walls["front"]; tx.location = (0, y * H, -.0012); tx.rotation_euler = (math.pi, 0, 0)
    tape = box(L + .02, .055, .003, (0, 0, H + 2 * T + .0025), M["tape"], .001)
    tape_end = box(.003, .055, .16, (-(L / 2) - .0035, 0, H + 2 * T - .08), M["tape"], .001)
    tape_end.hide_render = True

    def anim(t):
        for h, axis, s, (a, b) in hinges:
            k = smooth((t - a) / (b - a))
            if axis == "y": h.rotation_euler = (math.radians(90 * s * k), 0, 0)
            else: h.rotation_euler = (0, math.radians(-90 * s * k), 0)
        k = smooth((t - .78) / .1)
        tape.scale.x = max(k, .001); tape.location.x = -(L + .02) / 2 * (1 - k)
        tape.hide_render = k < .01
        tape_end.hide_render = t < .78

    def cam(t):
        k = smooth((t - .02) / .9)
        ctr = Vector((0, 0, .02 + .42 * k))
        r = 1.5 - .46 * k
        el = 64 - 46 * k
        az = -24 + 56 * t
        return ctr, r, el, az

    return [], dict(anim=anim, cam=cam, fit=5.2)

PRODUCTS = dict(battery=p_battery, heavy=p_heavy, returnable=p_returnable, design=p_design, expendable=p_expendable, ckd=p_ckd, onsite=p_onsite)
PRODUCTS.update(board=p_board, container=p_container, pallets=p_pallets, fold=p_fold)

# ───────────────────────── studio ─────────────────────────
def studio(floor_dark=False):
    sc = bpy.context.scene
    w = bpy.data.worlds.new("W"); w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.82, .84, .8, 1) if LIGHT else (.004, .006, .005, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .55 if LIGHT else 1
    sc.world = w
    fm = principled("floor", (.012, .017, .015), .5, .0)
    fl = box(40, 40, .1, (0, 0, -.05), fm, 0); fl.name = "floor"
    if LIGHT: fl.is_shadow_catcher = True
    def area(name, loc, energy, size, color=(1, 1, 1), look=(0, 0, .5)):
        l = bpy.data.lights.new(name, "AREA"); l.energy = energy; l.size = size; l.color = color
        o = bpy.data.objects.new(name, l); link(o); o.location = loc
        c = o.constraints.new("TRACK_TO"); c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
        t = bpy.data.objects.new(name + "_t", None); link(t); t.location = look; c.target = t
        return o
    if LIGHT:   # soft daylight studio: big key, neutral rims, overhead softbox
        area("key", (-3.2, -3.6, 6.4), 300, 9.0, (1, .98, .95))
        area("rim_g", (3.8, 3.2, 3.2), 120, 5.0, (1, 1, .98))
        area("rim_b", (-3.6, 3.6, 3.0), 60, 5.0, (.95, .98, 1))
        area("top", (0, 0, 5.2), 260, 7.0)
    else:
        area("key", (-2.6, -3.2, 6.2), 380, 5.0, (1, .97, .92))
        area("rim_g", (3.8, 3.2, 2.6), 330, 2.0, (.45, 1, .55))
        area("rim_b", (-3.6, 3.6, 2.4), 120, 2.0, (.4, .75, 1))
        area("top", (0, 0, 5.2), 140, 3.0)
    # glowing pedestal rings
    for r, mat, th in (() if LIGHT else ((1.55, M["lime"], .006), (2.1, M["teal"], .003))):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=th, location=(0, 0, .004), major_segments=128, minor_segments=8)
        o = bpy.context.object; o.data.materials.append(mat)
    cam = bpy.data.cameras.new("cam"); cam.lens = 58; cam.sensor_width = 36
    co = bpy.data.objects.new("cam", cam); link(co); sc.camera = co
    tgt = bpy.data.objects.new("tgt", None); link(tgt)
    c = co.constraints.new("TRACK_TO"); c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"; c.target = tgt
    return co, tgt

def setup_render(res, samples):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.samples = samples; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .02
    sc.cycles.use_denoising = True
    try: sc.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception: pass
    sc.cycles.max_bounces = 8; sc.cycles.glossy_bounces = 6; sc.cycles.transmission_bounces = 6
    pr = bpy.context.preferences.addons.get("cycles")
    if pr:
        cp = pr.preferences
        for be in ("OPTIX", "CUDA"):
            try:
                cp.compute_device_type = be; cp.get_devices()
                if any(d.type != "CPU" for d in cp.devices):
                    for d in cp.devices: d.use = d.type != "CPU"
                    sc.cycles.device = "GPU"; print("GPU:", be); break
            except Exception: continue
    sc.render.resolution_x = res; sc.render.resolution_y = int(res * 9 / 16); sc.render.resolution_percentage = 100
    sc.view_settings.view_transform = "Filmic"; sc.view_settings.look = "Medium High Contrast"
    sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 90
    if LIGHT:
        sc.render.film_transparent = True
        sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"

def smooth(x):
    x = max(0, min(1, x)); return x * x * (3 - 2 * x)

def run(key):
    reset(); build_materials()
    parts, cfg = PRODUCTS[key]()
    cam, tgt = studio(cfg.get("floor_dark", False))
    setup_render(RES, SAMPLES)
    root = bpy.data.objects.new("root", None); link(root)
    for p in parts: p.root.parent = root
    out = os.path.join(OUT, NAME or key); os.makedirs(out, exist_ok=True)
    sc = bpy.context.scene
    for i in FRAMES:
        t = i / max(1, COUNT - 1)
        f = smooth((t - .1) / .72)
        if "anim" in cfg:
            cfg["anim"](t); bpy.context.view_layer.update()
            ctr, r, eld, azd = cfg["cam"](t); a = math.radians(azd); el = math.radians(eld); d = r * cfg.get("fit", FIT)
            tgt.location = ctr
            cam.location = (ctr.x + math.sin(a) * math.cos(el) * d, ctr.y - math.cos(a) * math.cos(el) * d, ctr.z + math.sin(el) * d)
            sc.render.filepath = os.path.join(out, "f_%03d." % i + EXT)
            bpy.ops.render.render(write_still=True); print("rendered", key, i); continue
        for p in parts:
            fi = smooth((f - p.delay) / p.span) if p.span != 1.0 or p.delay else f
            if p.mode == "fill":
                p.root.location = p.explode * (1 - fi)
                for o in p.objs: o.hide_render = fi < .01
            else:
                p.root.location = p.explode * fi
        a = math.radians(cfg["az"][0] + (cfg["az"][1] - cfg["az"][0]) * t)
        bpy.context.view_layer.update()
        lo = Vector((1e9, 1e9, 1e9)); hi = Vector((-1e9, -1e9, -1e9))
        for p in parts:
            if p.noframe: continue
            for o in p.objs:
                for c in o.bound_box:
                    w = o.matrix_world @ Vector(c)
                    lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
        ctr = (lo + hi) / 2; dim = hi - lo
        r = max(dim.z * .62, math.hypot(dim.x, dim.y) * .42, .5)
        if "center" in cfg: ctr = Vector(cfg["center"]); r = cfg["radius"]
        d = r * cfg.get("fit", FIT); el = math.radians(cfg["el"] - 4 * f)
        tgt.location = (ctr.x, ctr.y, ctr.z)
        cam.location = (ctr.x + math.sin(a) * math.cos(el) * d, ctr.y - math.cos(a) * math.cos(el) * d, ctr.z + math.sin(el) * d)
        sc.render.filepath = os.path.join(out, "f_%03d." % i + EXT)
        bpy.ops.render.render(write_still=True)
        print("rendered", key, i)

for k in (KEYS if KEY == "all" else KEYS_EXTRA if KEY == "extra" else [KEY]):
    run(k)
