"""Battery page scroll scene, after Econovus' own UN3480 film: electric car -> body lifts -> battery comes out and opens ->
packed into a framed timber UN crate.   blender -b -P ev_story.py -- --count 96 --res 1280 --samples 56 --light --out renders_hd
The car is our own illustrative design, not a real model."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import families_kit
from families_kit import *
import packs_auto
from families_vehicles import interp
import solutions_parts as SP
_fam = open(os.path.join(HERE, "families.py"), encoding="utf8").read()
exec(compile("def world" + _fam.split("def world", 1)[1].split("\ndef run_family")[0], "families.py", "exec"), globals())

TOP = [(-2.17, .8), (-2.1, .93), (-1.9, 1.02), (-1.4, 1.085), (-1.02, 1.13), (-.68, 1.345), (-.34, 1.53), (.05, 1.605), (.7, 1.61), (1.3, 1.565), (1.72, 1.47), (1.95, 1.29), (2.1, 1.06), (2.2, .9)]
BELT = [(-2.17, .74), (-1.85, .9), (-1.2, .985), (0, 1.02), (1.2, 1.06), (1.9, 1.06), (2.2, .86)]
WID = [(-2.17, .66), (-2.08, .79), (-1.85, .88), (-1.3, .935), (0, .945), (1.3, .945), (1.9, .9), (2.1, .82), (2.2, .7)]

def sect(x):
    top, bl, w = interp(TOP, x), interp(BELT, x), interp(WID, x); k = max(0, min(1, (top - bl) / .42)); k = k * k * (3 - 2 * k); lo = .25 + .17 * abs(x / 2.2) ** 5
    ctw = w * .9 * (1 - k) + .655 * k; ctz = top - (.02 * (1 - k) + .07 * k)
    P = [(w * .93, lo), (w * .99, lo + .08), (w * 1.0, lo + .3), (w * .97, (bl + lo + .3) / 2), (w * 1.0, bl - .07), (w * .955, bl), (ctw, ctz), (ctw * .84, top - .012), (ctw * .45, top - .003), (0, top)]
    N = [4, 5, 5, 5, 4, 10, 4, 5, 6]; out = []
    for (a, b), n in zip(zip(P, P[1:]), N): out += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    out.append(P[-1]); f = [(-y, z) for y, z in out] + [(y, z) for y, z in reversed(out[:-1])]
    for _ in range(3): f = [f[0]] + [((f[i-1][0] + 2 * f[i][0] + f[i+1][0]) / 4, (f[i-1][1] + 2 * f[i][1] + f[i+1][1]) / 4) for i in range(1, len(f) - 1)] + [f[-1]]
    return f

def mats():
    M["white_paint"] = principled("white_paint", hexc("#eef0ee"), .22, .05, Clearcoat=1, Clearcoat_Roughness=.03)
    M["dglass"] = principled("dglass", hexc("#0b1214"), .04, 0, Clearcoat=1, Specular=.9); M["trim"] = cast("trim", "#1c1f20", .55, 0, 380, .1)
    M["drl"] = emissive("drl", "#ffffff", 2.2); M["tail"] = emissive("tail", "#d81a1a", 1.1); M["hv"] = principled("hv", hexc("#e2640f"), .4)
    M["ply"] = timber("ply", "#dcbf92", "#c9a574"); M["batten"] = timber("batten", "#d2ab76", "#b08350"); M["batteny"] = timber("batteny", "#d2ab76", "#b08350", "y")

def car():
    """real metres, front towards -x. Returns body, cabin, chassis"""
    W = M["white_paint"]; nx = 130; xs = [-2.17 + 4.37 * i / (nx - 1) for i in range(nx)]; S = [(x, sect(x)) for x in xs]
    def cap(x, s, dirn):                                        # rounded nose and tail
        zc = .62 if dirn < 0 else .7; return [(x + dirn * d, [(y * k, zc + (z - zc) * k) for y, z in s]) for k, d in ((.985, .014), (.95, .03), (.86, .044), (.62, .052), (.3, .055))]
    S = list(reversed(cap(S[0][0], S[0][1], -1))) + S + cap(S[-1][0], S[-1][1], 1); n = len(S[0][1])
    o = mesh("body", [(x, y, z) for x, s in S for y, z in s], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(S) - 1) for j in range(n)] + [tuple(range(n)), tuple(range((len(S) - 1) * n, len(S) * n))], W)
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    # kept as one closed solid: it cuts cleanly, and the dark glass fills the cabin openings
    def cut(*c):
        for q in c: boolean(o, q)
        drop(*c)
    cut(*[cyl(.395, 3, (x, 0, .35), W, "y", 96) for x in (-1.32, 1.32)])
    def part(cutter, mat, shrink=0):                            # lifts a region of the skin out as its own piece
        q = copy(o); boolean(q, cutter, "INTERSECT"); q.data.materials.clear(); q.data.materials.append(mat)
        for p in q.data.polygons: p.material_index = 0
        boolean(o, cutter); drop(cutter); return q
    B = []
    dlo = rounded([(-.93, 1.065), (-.36, 1.475), (.1, 1.54), (.85, 1.54), (1.38, 1.475), (1.62, 1.16), (1.56, 1.1)], .05)
    B.append(part(prism(dlo, "y", -1.3, 1.3), M["dglass"]))
    B.append(part(prism(rounded([(-.72, 1.15), (.72, 1.15), (.58, 1.505), (-.58, 1.505)], .07), "x", -1.12, -.05), M["dglass"]))
    B.append(part(prism(rounded([(-.64, 1.13), (.64, 1.13), (.52, 1.43), (-.52, 1.43)], .07), "x", 1.5, 2.3), M["dglass"]))
    B.append(part(box(5, 3, .5, (0, 0, .2), W, 0), M["trim"]))
    B.append(part(prism(rounded([(-.56, .5), (.56, .5), (.46, .66), (-.46, .66)], .04), "x", -2.5, -1.7), M["trim"]))
    B.append(part(prism([(-.86, .905), (.86, .905), (.86, .93), (-.86, .93)], "x", -2.5, -1.75), M["drl"]))
    for s in (-1, 1): B.append(part(prism(rounded([(s * .5, .78), (s * .84, .8), (s * .84, .868), (s * .5, .86)], .02), "x", -2.5, -1.7), M["dglass"])); B += [cyl(.026, .02, (-2.175 + .06 * k, s * (.6 + k * .085), .826), M["drl"], "x", 32) for k in (0, 1)]
    B.append(part(prism([(-.86, 1.0), (.86, 1.0), (.86, 1.032), (-.86, 1.032)], "x", 1.85, 2.5), M["tail"]))
    def ring(pts, ax, a, b, g=.009, r=.05):                     # shut lines
        c = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)); inn = [(p[0] + (c[0] - p[0]) * g * 2.6, p[1] + (c[1] - p[1]) * g * 2.6) for p in pts]
        u, v = prism(rounded(pts, r), ax, a, b), prism(rounded(inn, r), ax, a - .1, b + .1); boolean(u, v); drop(v); cut(u)
    for a, b in ((-1.3, -.6), (.6, 1.3)):
        ring([(-.82, .5), (-.82, 1.075), (.18, 1.075), (.18, .5)], "y", a, b); ring([(.2, .5), (.2, 1.075), (1.2, 1.075), (1.06, .74), (.98, .5)], "y", a, b)
    ring([(-2.0, -.74), (-1.06, -.84), (-1.06, .84), (-2.0, .74)], "z", .9, 1.5, .008)
    B.insert(0, o)
    for s in (-1, 1):
        for x in (-1.32, 1.32): B.append(tube([(x + .415 * math.cos(rad(a)), s * .925, .35 + .415 * math.sin(rad(a))) for a in range(-8, 189, 8)], 0, M["trim"], smooth_path=False, flat=(.024, .03)))
        B += [loft([(-.66, s * .985, 1.1, .035, .03), (-.62, s * 1.02, 1.115, .075, .058), (-.52, s * 1.03, 1.12, .08, .062), (-.47, s * 1.02, 1.12, .06, .045)], W, 24, 2, 2.6), box(.06, .09, .022, (-.58, s * .95, 1.07), M["trim"], .008), tube([(-.12, s * .6, 1.52), (.02, s * .6, 1.572), (.7, s * .59, 1.582), (1.28, s * .57, 1.54), (1.42, s * .56, 1.492)], .014, M["trim"])]
        B += [box(.2, .012, .026, (x, s * .945, .955), M["trim"], .008) for x in (.02, 1.0)] + [tube([(-.9, s * .935, .56), (0, s * .95, .57), (.95, s * .94, .58)], .006, M["trim"])]
    B += [loft([(1.48, 0, 1.512, .5, .012), (1.66, 0, 1.474, .57, .02), (1.86, 0, 1.418, .56, .012)], W, 24, 2, 3), box(.012, .44, .1, (-2.235, 0, .58), M["white"], .004)]
    pl = brandlogo((0, 0, 0), None, .36 / 5.2); pl.rotation_euler = (0, 0, rad(-90)); pl.location = (-2.243, .18, .558); B.append(pl)
    # cabin: floor, seats, dash
    C = [box(2.7, 1.5, .03, (.2, 0, .44), M["trim"], .01), box(.32, 1.42, .26, (-.86, 0, .86), M["trim"], .05), box(.02, .3, .18, (-.69, .0, 1.02), M["dglass"], .008), box(1.1, .2, .16, (-.1, 0, .52), M["trim"], .04)]
    C += [lathe([(.15, -.012), (.165, 0), (.15, .012), (.138, 0), (.15, -.012)], M["rubber"], (-.6, .38, .98), "x", 48)]
    st = packs_auto.seatpart()
    for x, y in ((.02, -.38), (.02, .38), (.92, -.38), (.92, .38)):
        g = packs_auto.inst(st, (x, y, .34))
        C += g
    packs_auto.hide(st)
    # chassis
    I, A = M["iron"], M["alu"]; H = []
    for s in (-1, 1): H += [box(2.3, .07, .11, (0, s * .74, .33), A, .012), box(.9, .06, .09, (-1.5, s * .42, .42), A, .012), box(.8, .06, .09, (1.5, s * .42, .42), A, .012)]
    for x in (-1.72, -1.1, 1.1, 1.72): H.append(box(.07, .95, .07, (x, 0, .42), A, .012))
    H += [box(.1, 1.2, .09, (-2.0, 0, .48), A, .02), box(.1, 1.2, .09, (2.0, 0, .5), A, .02)]
    for x, s2 in ((-1.32, 1), (1.32, -1)):                       # motor, inverter, shafts, suspension
        H += [lathe([(0, -.2), (.1, -.2), (.135, -.18), (.14, -.15), (.14, .13), (.12, .17), (0, .17)], A, (x, .08, .36), "y", 80)] + [lathe([(.139, k), (.146, k), (.146, k + .008), (.139, k + .008)], A, (x, .08, .36), "y", 72) for k in (-.12, -.08, -.04, 0, .04, .08)]
        H += [box(.2, .22, .2, (x, -.16, .36), I, .03), box(.3, .34, .09, (x, .02, .55), M["plastic"], .02), box(.18, .1, .012, (x, .02, .598), M["limesolid"], .003)] + [tube([(x + s2 * .1, .0 + k * .05, .57), (x + s2 * .28, k * .06, .5), (x + s2 * .5, k * .06, .36)], .014, M["hv"]) for k in (-1, 0, 1)]
        for s in (-1, 1):
            H += [cyl(.018, .5, (x, s * .52, .35), M["machined"], "y", 24), lathe([(.06, 0), (.15, 0), (.15, .022), (.06, .022)], M["machined"], (x, s * .74, .35), "y", 64), box(.1, .07, .13, (x + .11, s * .75, .41), M["limesolid"], .015), tube([(x - .2, s * .42, .28), (x, s * .72, .26), (x + .2, s * .42, .28)], .018, I), tube([(x - .13, s * .44, .5), (x, s * .7, .5), (x + .13, s * .44, .5)], .014, I), cyl(.022, .36, (x, s * .6, .56), M["machined"], "z", 24)]
            H.append(tube([(x + .052 * math.cos(i * .42), s * .6 + .052 * math.sin(i * .42), .42 + .0035 * i) for i in range(84)], .0085, M["limesolid"], res=2, smooth_path=False)); H += SP.car_wheel((x, s * .83, .34), s)
    return B, C, H

def framed(L, H, at, axis, nx, nz=1, t=.014, b=.05, d=.016):
    """plywood panel with timber battens, as on the client's crate. axis y: panel in x,z facing -y; x: in y,z; z: lid"""
    X, Y, Z = at; o = []; s = -1 if axis in ("y", "x") else 1
    def bx(u, v, w, h, off, m): return {"y": lambda: box(w, d if off else t, h, (X + u, Y + (s * (t / 2 + d / 2) if off else 0), Z + v), m, .002), "x": lambda: box(d if off else t, w, h, (X + (s * (t / 2 + d / 2) if off else 0), Y + u, Z + v), m, .002), "z": lambda: box(w, h, d if off else t, (X + u, Y + v, Z + (t / 2 + d / 2 if off else 0)), m, .002)}[axis]()
    H1 = M["batteny"] if axis == "x" else M["batten"]; o.append(bx(0, 0, L, H, 0, M["ply"]))
    for k in range(nz + 1): o.append(bx(0, -H / 2 + b / 2 + (H - b) * k / nz, L, b, 1, H1))
    for k in range(nx + 1):
        for j in range(nz): hh = (H - b) / nz - b; o.append(bx(-L / 2 + b / 2 + (L - b) * k / nx, -H / 2 + b + hh / 2 + (H - b) * j / nz, b, hh, 1, M["batteny"] if axis == "z" else M["batten"]))
    return o

def build():
    s = .46; G = {}
    def group(name, pieces=(), objs=()):
        e = bpy.data.objects.new("g_" + name, None); link(e); G[name] = e
        for q in objs: q.parent = e
        return e
    B, C, H = car()
    for n, o in (("body", B), ("cabin", C), ("chassis", H)): e = group(n, objs=o); e.scale = (s, s, s)
    P, _ = SP.battery()                                         # pallet, foam, tray, cooling, modules, cover, then the old crate
    for p in P[6:]:
        for o in p.objs: o.hide_render = True; o.parent = None; o.location = (0, 0, -60)
    e = group("battery")
    for p in P[2:6]: p.root.parent = e
    e2 = group("base")
    for p in P[:2]: p.root.parent = e2
    L, W, H_, z0 = 1.3, .86, .44, .13; y = -W / 2; walls = []
    f = framed(L, H_, (0, -W / 2 - .007, z0 + H_ / 2), "y", 4); fy = -W / 2 - .0143
    f += SP.class9(.165, z0 + .22, fy, .1) + [brandlogo((-.275, fy - .0012, z0 + .283), None, .237 / 5.2)] + SP.un_label(.487, z0 + .225, fy, .17) + [text("UN-CERTIFIED PACKAGING", (-.272, fy - .0004, z0 + .235), (rad(90), 0, 0), .0165, M["ink"], .0003), text("LITHIUM-ION BATTERIES", (-.272, fy - .0004, z0 + .208), (rad(90), 0, 0), .0165, M["ink"], .0003)]
    walls.append((Piece(f, fold=((0, -W / 2, z0), "x", 1), move=(0, -.03, -z0 + .03))))
    walls.append(Piece(framed(W, H_, (-L / 2 - .007, 0, z0 + H_ / 2), "x", 3), fold=((-L / 2, 0, z0), "y", -1), move=(-.03, 0, -z0 + .03)))
    walls.append(Piece([box(L, .014, H_, (0, W / 2 + .007, z0 + H_ / 2), M["ply"], .002)], fold=((0, W / 2, z0), "x", -1), move=(0, .03, -z0 + .03)))
    walls.append(Piece([box(.014, W, H_, (L / 2 + .007, 0, z0 + H_ / 2), M["ply"], .002)], fold=((L / 2, 0, z0), "y", 1), move=(.03, 0, -z0 + .03)))
    lid = Piece(framed(L + .07, W + .07, (0, 0, z0 + H_ + .008), "z", 4, 2)); return G, P[2:6], walls, lid

# slow turns for the resting poses: --turn car|lift|cells|pallet|crate renders 41 views of one moment, 12 degrees either side
TURNS = dict(car=0, lift=26, cells=51, pallet=75, crate=95); TURN = arg("--turn"); VIEWS = 41
def ramp(t, a, b): return smooth((t - a) / (b - a))
def mix(a, b, k): return a + (b - a) * k

NIGHT = "--night" in argv          # the part of the scene that plays in the black section: same camera, dark studio light, still transparent
def night():
    w = bpy.context.scene.world.node_tree.nodes["Background"]; w.inputs[0].default_value = (.03, .045, .038, 1); w.inputs[1].default_value = 1
    for n, e, size, col in (("key", 330, 4.5, (1, .97, .92)), ("rim_g", 420, 2.2, (.45, 1, .55)), ("rim_b", 210, 2.4, (.4, .75, 1)), ("top", 120, 3, (1, 1, 1))): l = bpy.data.lights[n]; l.energy, l.size, l.color = e, size, col
    for r_, m, th in ((.93, "lime", .004), (1.1, "teal", .0024)):
        bpy.ops.mesh.primitive_torus_add(major_radius=r_, minor_radius=th, location=(0, 0, .004), major_segments=160, minor_segments=8); bpy.context.object.data.materials.append(M[m])

def main():
    reset(); families_kit.FONT = None; families_kit.LOGO.clear(); ALPHA["front"].clear(); ALPHA["rear"].clear(); build_materials(); family_materials(); SP.extra_materials(); packs_auto.extra(); mats()
    G, bat, walls, lid = build(); cam, _ = studio(); cam.constraints.clear(); night() if NIGHT else world(); fill_light(); setup_render(RES, SAMPLES)
    if NIGHT: bpy.data.lights["front"].energy = 95
    sc = bpy.context.scene; sc.render.use_persistent_data = True; sc.cycles.adaptive_threshold = .035; sc.cycles.max_bounces = 6; sc.cycles.transparent_max_bounces = 16; cam.data.lens = 70
    try: sc.cycles.denoiser = "OPTIX"
    except Exception: pass
    out = os.path.join(OUT, f"evturn-{TURN}" if TURN else "evstory-night" if NIGHT else "evstory-light"); os.makedirs(out, exist_ok=True); print("OBJECTS", len(bpy.data.objects), "FACES", sum(len(m.polygons) for m in bpy.data.meshes))
    # what the camera keeps in view: (time, (x0, x1, y0, y1, z0, z1)). It starts on the car, then follows the battery down.
    BOX = [(0, (-1.06, 1.06, -.48, .48, 0, .77)), (.06, (-1.06, 1.06, -.48, .48, 0, .77)), (.25, (-1.05, 1.05, -.48, .48, .05, 2.02)), (.3, (-1.05, 1.05, -.48, .48, .05, 2.02)), (.42, (-.66, .66, -.42, .42, .16, 1.2)),
           (.58, (-.66, .66, -.42, .42, .16, 1.2)), (.7, (-.86, .86, -.6, .6, 0, .78)), (.79, (-.95, .95, -.72, .6, 0, .72)), (.95, (-.72, .72, -.5, .5, 0, .64)), (1, (-.72, .72, -.5, .5, 0, .64))]
    def look(t):
        for (a, p), (b, q) in zip(BOX, BOX[1:]):
            if a <= t <= b: k = ramp(t, a, b); r = [mix(u, v, k) for u, v in zip(p, q)]; break
        return [Vector((x, y, z)) for x in r[:2] for y in r[2:4] for z in r[4:]]
    s = .46; bw = G["battery"]; base = G["base"]
    for i in (range(VIEWS) if TURN else FRAMES):
        fn = os.path.join(out, "f_%03d.png" % i)
        if os.path.exists(fn) and "--again" not in argv: continue
        t = (TURNS[TURN] if TURN else i) / max(1, COUNT - 1); swing = (-12 + 24 * i / (VIEWS - 1)) if TURN else 0
        rise, part, gone = ramp(t, .06, .25), ramp(t, .08, .26), ramp(t, .3, .43)      # the car lifts and comes apart, then leaves at the top
        G["chassis"].location = (0, 0, rise * .62 + gone * 2.6); G["cabin"].location = (0, 0, rise * .62 + part * .3 + gone * 2.8); G["body"].location = (0, 0, rise * .62 + part * .66 + gone * 3)
        for n in ("body", "cabin", "chassis"):
            for o in G[n].children_recursive: o.hide_render = t > .435 or o.location.z < -40
        out_ = ramp(t, .1, .4); k = mix(.83, 1, out_); bw.scale = (k * mix(1.02, 1, out_), k, mix(.62, 1, out_))
        dz = mix(.128 - .185 * .62, .2, out_); dz = mix(dz, .36, ramp(t, .58, .66)); dz = mix(dz, 0, ramp(t, .7, .79)); bw.location = (0, 0, dz)
        op = ramp(t, .41, .5) * (1 - ramp(t, .575, .655))
        for p, h in zip(bat, (0, .13, .28, .5)): p.root.location = p.home + Vector((0, 0, h * op))
        b_in = ramp(t, .59, .7); base.location = (0, 0, 0); hid = t < .585
        base.location = (mix(-3.2, 0, b_in), 0, 0)
        for o in base.children_recursive: o.hide_render = hid
        w_in = ramp(t, .68, .75)
        for p, (a, b), d in zip(walls, ((.85, .93), (.82, .9), (.79, .87), (.8, .88)), ((0, -1), (-1, 0), (0, 1), (1, 0))):
            p.set(1 - ramp(t, a, b)); p.root.location += Vector((d[0] * 3 * (1 - w_in), d[1] * 3 * (1 - w_in), 0))
            for o in p.objs: o.hide_render = t < .675
        l = ramp(t, .9, .98); lid.root.location = lid.home + Vector((0, .5 * (1 - l), 1.1 * (1 - l) + (1 - ramp(t, .84, .9)) * 1.6))
        for o in lid.objs: o.hide_render = t < .84
        bpy.context.view_layer.update(); frame(cam, look(t), mix(-52, -34, ramp(t, 0, .42)) + 5 * t + swing, mix(17, 24, ramp(t, .1, .42)), .9, 9 / 16)
        sc.render.filepath = fn; bpy.ops.render.render(write_still=True); print("rendered ev", i, flush=True)

main()
