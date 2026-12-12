"""Modelling kit for the automotive part families (see families.py). Reuses materials and helpers from build_packaging.py."""
import os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "build_packaging.py"), encoding="utf8").read().split("\nfor k in (KEYS")[0]
exec(compile(_src, "build_packaging.py", "exec"), globals())

ALPHA = {"front": [], "rear": []}       # alpha sockets of the see-through walls, driven per frame
rad = math.radians

# ───────────── materials ─────────────
def cast(name, col, rough=.45, metal=1, scale=160, bump=.12, var=.12):
    """metal or plastic with a fine surface grain and slight roughness variation"""
    m = principled(name, hexc(col), rough, metal); t = m.node_tree; n = t.nodes; l = t.links; b = n["Principled BSDF"]
    tc = n.new("ShaderNodeTexCoord"); nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 6
    bm = n.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = bump; bm.inputs["Distance"].default_value = .004
    nz2 = n.new("ShaderNodeTexNoise"); nz2.inputs["Scale"].default_value = 9; nz2.inputs["Detail"].default_value = 4
    mr = n.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = max(.03, rough - var); mr.inputs["To Max"].default_value = min(1, rough + var)
    l.new(tc.outputs["Object"], nz.inputs["Vector"]); l.new(nz.outputs["Fac"], bm.inputs["Height"]); l.new(bm.outputs["Normal"], b.inputs["Normal"])
    l.new(tc.outputs["Object"], nz2.inputs["Vector"]); l.new(nz2.outputs["Fac"], mr.inputs["Value"]); l.new(mr.outputs["Result"], b.inputs["Roughness"])
    return m

def timber(name, light, dark, axis="x"):
    m = principled(name, hexc(light), .72); t = m.node_tree; n = t.nodes; l = t.links; b = n["Principled BSDF"]
    tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); oi = n.new("ShaderNodeObjectInfo"); cb = n.new("ShaderNodeCombineXYZ")
    mp.inputs["Scale"].default_value = (1.4, 20, 20) if axis == "x" else (20, 1.4, 20)
    ml = n.new("ShaderNodeMath"); ml.operation = "MULTIPLY"; ml.inputs[1].default_value = 37
    l.new(oi.outputs["Random"], ml.inputs[0])
    for i in range(3): l.new(ml.outputs[0], cb.inputs[i])
    l.new(tc.outputs["Object"], mp.inputs["Vector"]); l.new(cb.outputs[0], mp.inputs["Location"])
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.2; nz.inputs["Detail"].default_value = 9; nz.inputs["Distortion"].default_value = .7
    rp = n.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].position = .33; rp.color_ramp.elements[1].position = .68
    rp.color_ramp.elements[0].color = (*hexc(dark), 1); rp.color_ramp.elements[1].color = (*hexc(light), 1)
    bm = n.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = .25; bm.inputs["Distance"].default_value = .003
    l.new(mp.outputs[0], nz.inputs["Vector"]); l.new(nz.outputs["Fac"], rp.inputs[0]); l.new(rp.outputs[0], b.inputs["Base Color"]); l.new(nz.outputs["Fac"], bm.inputs["Height"]); l.new(bm.outputs[0], b.inputs["Normal"])
    return m

def xray(name, group, tone, dark, flute, bump, boost=1.0):
    """board that starts see-through; its alpha is animated"""
    m = kraft(name, tone, dark, flute, bump); n = m.node_tree.nodes
    ALPHA[group].append((n["Principled BSDF"].inputs["Alpha"], boost)); return m

def family_materials():
    M["alu"] = cast("alu", "#b9bec2", .4, 1, 220, .22)
    M["iron"] = cast("iron", "#5d646a", .5, .85, 200, .3)
    M["machined"] = cast("machined", "#d5dade", .2, 1, 400, .04, .06)
    M["chrome"] = principled("chrome", hexc("#e8ecee"), .07, 1)
    M["plastic"] = cast("plastic", "#23272a", .5, 0, 420, .1)
    M["gloss"] = principled("gloss", hexc("#0e1012"), .18, 0, Clearcoat=.7)
    M["rubber"] = cast("rubber", "#1a1b1c", .72, 0, 260, .1)
    M["red"] = principled("red", hexc("#b4141c"), .24, .15, Clearcoat=1, Clearcoat_Roughness=.04)
    M["zinc"] = cast("zinc", "#a9b0b5", .42, .82, 260, .05, .08)
    M["zincdark"] = cast("zincdark", "#7d858b", .48, .8, 260, .06, .08)
    M["copper"] = cast("copper", "#a8683a", .34, 1, 300, .08)
    M["gold"] = cast("gold", "#b98f3e", .28, 1, 300, .05)
    M["axle"] = cast("axle", "#1d2a26", .42, .35, 240, .22)
    M["rust"] = cast("rust", "#6d5a4e", .6, .7, 160, .3)
    M["pine"] = timber("pine", "#d9b483", "#b98a56"); M["piney"] = timber("piney", "#d4ad7b", "#b28350", "y")
    M["board"] = kraft("board", "#c89d6d", "#b0875a", 150, .12)
    M["edge"] = kraft("edge", "#a67c50", "#6d4c2c", 420, .9)
    M["green_t"] = principled("green_t", hexc("#1b6b2a"), .6)
    M["ink"] = principled("ink", hexc("#23301f"), .7)
    M["xf"] = xray("xf", "front", "#c99f70", "#c2976a", 150, .02); M["xfe"] = xray("xfe", "front", "#a67c50", "#6d4c2c", 420, .1, 3.6)
    M["xr"] = xray("xr", "rear", "#c99f70", "#c2976a", 150, .02); M["xre"] = xray("xre", "rear", "#a67c50", "#6d4c2c", 420, .1, 3.6)
    M["lampglass"] = principled("lampglass", (1, 1, 1), .03, 0, Transmission=.85, IOR=1.45)

# ───────────── geometry ─────────────
def finish(o, mat, smooth_angle=35, bevel=0, segs=2):
    me = o.data
    if mat: me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    me.use_auto_smooth = True; me.auto_smooth_angle = rad(smooth_angle)
    if bevel:
        m = o.modifiers.new("bv", "BEVEL"); m.width = bevel; m.segments = segs; m.limit_method = "ANGLE"; m.angle_limit = rad(35)
    return o

def mesh(name, verts, faces, mat, **kw):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new(name, me); link(o); return finish(o, mat, **kw)

ROT = {"z": (0, 0, 0), "x": (0, rad(90), 0), "-x": (0, rad(-90), 0), "y": (rad(-90), 0, 0), "-y": (rad(90), 0, 0)}

def lathe(profile, mat, loc=(0, 0, 0), axis="z", segs=96, angle=28, bevel=0):
    """profile: [(radius, height)] revolved about the axis"""
    vs, fs = [], []; n = len(profile)
    for i in range(segs):
        a = 2 * math.pi * i / segs
        vs += [(r * math.cos(a), r * math.sin(a), h) for r, h in profile]
    for i in range(segs):
        j = (i + 1) % segs
        for k in range(n - 1): fs.append((i * n + k, j * n + k, j * n + k + 1, i * n + k + 1))
    o = mesh("lathe", vs, fs, None); bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    finish(o, mat, angle, bevel); o.location = loc; o.rotation_euler = ROT[axis]; return o

def tube(pts, r, mat, cyclic=False, res=10, smooth_path=True, flat=None):
    """round hose or pipe through the points; flat=(half width, half thickness) makes a belt instead"""
    cu = bpy.data.curves.new("tube", "CURVE"); cu.dimensions = "3D"; cu.resolution_u = res; cu.bevel_resolution = 5; cu.use_fill_caps = True
    if smooth_path and len(pts) > 2:
        s = cu.splines.new("BEZIER"); s.bezier_points.add(len(pts) - 1)
        for p, c in zip(s.bezier_points, pts): p.co = c; p.handle_left_type = p.handle_right_type = "AUTO"
    else:
        s = cu.splines.new("POLY"); s.points.add(len(pts) - 1)
        for p, c in zip(s.points, pts): p.co = (*c, 1)
    s.use_cyclic_u = cyclic
    if flat:
        pr = bpy.data.curves.new("prof", "CURVE"); q = pr.splines.new("POLY"); q.points.add(3); w, h = flat
        for p, c in zip(q.points, ((-w, -h), (w, -h), (w, h), (-w, h))): p.co = (*c, 0, 1)
        q.use_cyclic_u = True; po = bpy.data.objects.new("prof", pr); link(po); po.hide_render = True; cu.bevel_mode = "OBJECT"; cu.bevel_object = po
    else: cu.bevel_depth = r
    o = bpy.data.objects.new("tube", cu); link(o); cu.materials.append(mat); return o

def bolt(loc, axis="z", r=.009, mat=None):
    o = [cyl(r, r * 1.1, loc, mat or M["machined"], "z", 6), cyl(r * 1.45, r * .35, loc, mat or M["machined"], "z", 20)]
    for q in o: q.rotation_euler = ROT[axis]
    return o

def bolt_ring(c, R, n, axis="z", r=.009, mat=None, phase=0):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n + phase; u, v = R * math.cos(a), R * math.sin(a)
        p = {"z": (u, v, 0), "x": (0, u, v), "-x": (0, u, v), "y": (u, 0, v), "-y": (u, 0, v)}[axis]
        out += bolt((c[0] + p[0], c[1] + p[1], c[2] + p[2]), axis, r, mat)
    return out

def loft(stations, mat, rings=28, sub=2, p=2.4):
    """closed skin through super-ellipse sections: (x, y, z, half width y, half height z)"""
    vs, fs = [], []
    for x, y, z, ry, rz in stations:
        for i in range(rings):
            a = 2 * math.pi * i / rings; c, s = math.cos(a), math.sin(a)
            vs.append((x, y + ry * math.copysign(abs(c) ** (2 / p), c), z + rz * math.copysign(abs(s) ** (2 / p), s)))
    for k in range(len(stations) - 1):
        for i in range(rings):
            j = (i + 1) % rings; fs.append((k * rings + i, k * rings + j, (k + 1) * rings + j, (k + 1) * rings + i))
    fs.append(tuple(reversed(range(rings)))); fs.append(tuple(range((len(stations) - 1) * rings, len(stations) * rings)))
    o = mesh("loft", vs, fs, mat, smooth_angle=60); m = o.modifiers.new("s", "SUBSURF"); m.levels = m.render_levels = sub; return o

def prism(poly, axis, a, b, mat=None):
    """polygon extruded along y (poly in x,z) or x (poly in y,z) or z (poly in x,y)"""
    n = len(poly); f = {"y": lambda u, v, w: (u, w, v), "x": lambda u, v, w: (w, u, v), "z": lambda u, v, w: (u, v, w)}[axis]
    vs = [f(u, v, a) for u, v in poly] + [f(u, v, b) for u, v in poly]
    fs = [tuple(range(n)), tuple(reversed(range(n, 2 * n)))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
    o = mesh("prism", vs, fs, mat); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o

def rounded(poly, r, n=6):
    """rounds the corners of a 2D polygon"""
    out = []; N = len(poly)
    for i in range(N):
        p0, p1, p2 = Vector(poly[i - 1]), Vector(poly[i]), Vector(poly[(i + 1) % N])
        d1, d2 = (p0 - p1), (p2 - p1); k = min(r, d1.length * .45, d2.length * .45); a, b = p1 + d1.normalized() * k, p1 + d2.normalized() * k
        for j in range(n + 1):
            t = j / n; out.append(tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * p1 + t * t * b))
    return out

def boolean(o, cutter, op="DIFFERENCE"):
    m = o.modifiers.new("b", "BOOLEAN"); m.operation = op; m.solver = "EXACT"; m.object = cutter; bake(o)
    return o

def bake(o):
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me
    for p in me.polygons: p.use_smooth = True
    me.use_auto_smooth = True; me.auto_smooth_angle = rad(32); return o

def copy(o):
    c = o.copy(); c.data = o.data.copy(); link(c); return c

def drop(*objs):
    for o in objs: bpy.data.objects.remove(o, do_unlink=True)

# ───────────── the real Econovus wordmark, from the site's own artwork ─────────────
LOGO = {}
def brandlogo(loc, rot=None, size=.085, mat=None, extrude=0):
    """prints website-v2/public/figma/wordmark-header.svg on a face looking towards -y; loc is its lower left corner.
    White material gives a one-colour logo, anything else the brand colours."""
    mono = mat is not None and mat.name.startswith("white"); key = "mono" if mono else "colour"
    if key not in LOGO:
        svg = os.path.join(HERE, "..", "website-v2", "public", "figma", "wordmark-header.svg")
        before = set(bpy.data.objects); bpy.ops.import_curve.svg(filepath=svg); new = [o for o in bpy.data.objects if o not in before and o.type == "CURVE"]
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); vs, fs, mi, mats = [], [], [], []
        for i, o in enumerate(new):
            o.data.dimensions = "2D"; o.data.fill_mode = "FRONT"; o.data.resolution_u = 12
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
        for i, o in enumerate(new):
            d = o.data.materials[0].diffuse_color if o.data.materials else (.01, .17, .04, 1)     # the fill the importer read from this very path
            c = (1, 1, 1) if mono else tuple(round(v, 4) for v in d[:3])
            if c not in mats: mats.append(c)
            me = o.evaluated_get(dg).to_mesh(); n = len(vs); vs += [o.matrix_world @ v.co for v in me.vertices]
            for p in me.polygons: fs.append([n + k for k in p.vertices]); mi.append(mats.index(c))
        x0 = min(v.x for v in vs); x1 = max(v.x for v in vs); y0 = min(v.y for v in vs); k = 1 / (x1 - x0)
        me = bpy.data.meshes.new("logo"); me.from_pydata([((v.x - x0) * k, 0, (v.y - y0) * k) for v in vs], [], fs); me.update()
        for c in mats: me.materials.append(principled("logo" + str(c), c, .55))
        for p, m in zip(me.polygons, mi): p.material_index = m
        for o in new: bpy.data.objects.remove(o, do_unlink=True)
        LOGO[key] = me
    o = bpy.data.objects.new("logo", LOGO[key]); link(o); w = size * 5.2; o.scale = (w, 1, w); o.location = (loc[0], loc[1] - .0012, loc[2]); return o

# ───────────── pack pieces ─────────────
def wall(sx, sy, sz, loc, group):
    """corrugated wall: see-through faces, darker fluted edges that stay readable"""
    o = box(sx, sy, sz, loc, M["xf" if group == "front" else "xr"], .0018); o.data.materials.append(M["xfe" if group == "front" else "xre"])
    k = min(range(3), key=lambda i: (sx, sy, sz)[i])
    for p in o.data.polygons: p.material_index = 0 if abs(p.normal[k]) > .5 else 1
    return o

def slab(sx, sy, sz, loc, mat=None):
    """solid board with fluted edges"""
    o = box(sx, sy, sz, loc, mat or M["board"], .002); o.data.materials.append(M["edge"]); k = min(range(3), key=lambda i: (sx, sy, sz)[i])
    for p in o.data.polygons: p.material_index = 0 if abs(p.normal[k]) > .5 else 1
    return o

def timber_pallet(L, W, h=.13):
    o = []; n = max(5, int(W / .13))
    for i in range(n): o.append(box(L, W / n * .78, .018, (0, -W / 2 + W / n * (i + .5), h - .009), M["pine"], .003))
    for x in (-L / 2 + .05, 0, L / 2 - .05): o.append(box(.1, W, .018, (x, 0, h - .027), M["piney"], .003))
    for x in (-L / 2 + .06, 0, L / 2 - .06):
        for y in (-W / 2 + .05, 0, W / 2 - .05): o.append(box(.11, .095, h - .054, (x, y, .018 + (h - .054) / 2), M["pine"], .004))
    for y in (-W / 2 + .05, 0, W / 2 - .05): o.append(box(L, .095, .018, (0, y, .009), M["pine"], .003))
    for i in range(n):
        for x in (-L / 2 + .05, 0, L / 2 - .05):
            for d in (-.022, .022): o.append(cyl(.0042, .002, (x + d, -W / 2 + W / n * (i + .5), h + .0006), M["steel"], "z", 10))
    return o

def paper_feet(L, W, h=.13):
    o = [slab(L, W, .03, (0, 0, h - .015))]
    for x in (-L / 2 + .09, 0, L / 2 - .09):
        for y in (-W / 2 + .09, 0, W / 2 - .09):
            if x or y or True: o.append(slab(.15, .15, h - .03, (x, y, (h - .03) / 2)))
    return o

def marks(x, z, y, s=1.0):
    """printed handling marks, a label and the wordmark on the front (-y) face"""
    o = []
    for i in (0, 1):
        cx = x + i * .05 * s
        o.append(prism([(cx - .018 * s, z + .02 * s), (cx, z + .05 * s), (cx + .018 * s, z + .02 * s)], "y", y - .0012, y, M["ink"]))
        o.append(prism([(cx - .006 * s, z - .02 * s), (cx + .006 * s, z - .02 * s), (cx + .006 * s, z + .022 * s), (cx - .006 * s, z + .022 * s)], "y", y - .0012, y, M["ink"]))
    o.append(box(.072 * s + .02, .0012, .005 * s, (x + .025 * s, y - .0006, z - .032 * s), M["ink"], 0))
    return o

def label(x, z, y, w=.16):
    o = [box(w, .0015, w * .66, (x, y - .0008, z), M["white"], .0003)]; random.seed(4); u = -w * .4
    while u < w * .3:
        k = random.choice((.0016, .003, .0045)); o.append(box(k, .0006, w * .22, (x + u, y - .0018, z - w * .14), M["ink"], 0)); u += k + random.choice((.002, .0035))
    for i in range(3): o.append(box(w * (.7, .5, .6)[i], .0006, .0035, (x - w * .4 + w * (.7, .5, .6)[i] / 2, y - .0018, z + w * (.22 - i * .08)), M["ink"], 0))
    return o

class Piece:
    """a group that moves as one. move: offset when open. fold: hinge point + axis, folds flat onto the floor"""
    def __init__(self, objs, move=(0, 0, 0), fold=None, span=(0, 1), noframe=False):
        self.root = bpy.data.objects.new("piece", None); link(self.root); self.objs = list(objs); self.move = Vector(move); self.fold = fold; self.span = span; self.noframe = noframe
        self.home = Vector(fold[0]) if fold else Vector((0, 0, 0))
        self.root.location = self.home
        for o in self.objs: o.parent = self.root; o.location = Vector(o.location) - self.home
    def set(self, f):
        a, b = self.span; k = smooth((f - a) / (b - a))
        self.root.location = self.home + self.move * k
        if self.fold:
            ax, sg = self.fold[1], self.fold[2]
            self.root.rotation_euler = (rad(90 * sg * k), 0, 0) if ax == "x" else (0, rad(90 * sg * k), 0)

def crate(L, W, H, z0, t=.022, lid_up=.5, tall_lid=0, brand_size=.085, strap_x=None, lid_mat=None):
    """four see-through walls (front two fold down, rear two step back), lid and straps"""
    z = z0 + H / 2; P = []
    f = [wall(L, t, H, (0, -W / 2 + t / 2, z), "front")] + marks(L / 2 - .17, z0 + H * .72, -W / 2) + label(L / 2 - .15, z0 + H * .3, -W / 2, .15)
    hb = min(.15, H * .2); lw = min(L * .5, hb * .6 / .1213)          # solid printed band along the bottom edge, so the logo reads clearly
    f.append(slab(L, .004, hb, (0, -W / 2 - .0005, z0 + hb / 2))); tx = brandlogo((-L / 2 + .05, -W / 2 - .003, z0 + (hb - lw * .1213) / 2), None, lw / 5.2); f.append(tx)
    P.append(Piece(f, fold=((0, -W / 2, z0), "x", 1), move=(0, -.03, -z0 + t), span=(.12, .75)))
    P.append(Piece([wall(t, W - 2 * t, H, (-L / 2 + t / 2, 0, z), "front")], fold=((-L / 2, 0, z0), "y", -1), move=(-.03, 0, -z0 + t), span=(.2, .83)))
    P.append(Piece([wall(L, t, H, (0, W / 2 - t / 2, z), "rear")], move=(0, .14, 0), span=(.1, .7)))
    P.append(Piece([wall(t, W - 2 * t, H, (L / 2 - t / 2, 0, z), "rear")], move=(.14, 0, 0), span=(.1, .7)))
    zt = z0 + H; m = lid_mat
    lid = [wall(L + .03, W + .03, .02, (0, 0, zt + .011), "front")] if m is None else [slab(L + .03, W + .03, .02, (0, 0, zt + .011), m)]
    s = tall_lid or .06
    for sy in (-1, 1): lid.append(wall(L + .03, .012, s, (0, sy * (W / 2 + .009), zt - s / 2 + .001), "front"))
    for sx in (-1, 1): lid.append(wall(.012, W + .006, s, (sx * (L / 2 + .009), 0, zt - s / 2 + .001), "front"))
    P.append(Piece(lid, move=(0, .34, lid_up), span=(0, .8)))
    return P
