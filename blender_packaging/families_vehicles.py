"""Body in white, motorcycle and door panels. Modelled in real metres, then scaled into the pack."""
from families_kit import *

def scaled(p, s, z):
    p.root.scale = (s, s, s); p.home = Vector((0, 0, z)); return p

def interp(pts, x):
    """smooth monotone interpolation through (x, value) points"""
    if x <= pts[0][0]: return pts[0][1]
    if x >= pts[-1][0]: return pts[-1][1]
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        if x0 <= x <= x1:
            def sl(a, b): return (b[1] - a[1]) / (b[0] - a[0])
            s = sl(pts[i], pts[i + 1]); m0 = s if i == 0 else (0 if sl(pts[i - 1], pts[i]) * s <= 0 else (sl(pts[i - 1], pts[i]) + s) / 2)
            m1 = s if i == len(pts) - 2 else (0 if sl(pts[i + 1], pts[i + 2]) * s <= 0 else (sl(pts[i + 1], pts[i + 2]) + s) / 2)
            h = x1 - x0; t = (x - x0) / h
            return (2*t**3 - 3*t*t + 1) * y0 + (t**3 - 2*t*t + t) * h * m0 + (-2*t**3 + 3*t*t) * y1 + (t**3 - t*t) * h * m1

# ───────────── body in white ─────────────
TOP = [(-2.22, .66), (-2.12, .75), (-1.85, .84), (-1.35, .93), (-.9, .985), (-.55, 1.16), (-.15, 1.345), (.2, 1.415), (.55, 1.425), (.95, 1.385), (1.35, 1.27), (1.72, 1.1), (1.88, 1.065), (2.1, 1.05), (2.22, .97)]
BELT = [(-2.22, .6), (-1.85, .75), (-1.2, .84), (-.6, .885), (.5, .925), (1.4, .97), (2.0, .95), (2.22, .88)]
WID = [(-2.22, .62), (-2.12, .72), (-1.85, .82), (-1.2, .885), (0, .9), (1.2, .895), (1.8, .85), (2.1, .78), (2.22, .7)]

def section(x):
    top, bl, w = interp(TOP, x), interp(BELT, x), interp(WID, x); k = max(0, min(1, (top - bl) / .42)); k = k * k * (3 - 2 * k)
    ctw = w * .9 * (1 - k) + .6 * k; ctz = top - (.02 * (1 - k) + .075 * k)
    P = [(w * .89, .2), (w * .975, .3), (w * .998, .5), (w * .985, (bl + .5) / 2 + .03), (w * .995, bl - .07), (w * .95, bl), (ctw, ctz), (ctw * .84, top - .012), (ctw * .45, top - .003), (0, top)]
    N = [4, 5, 5, 4, 4, 10, 4, 5, 6]; out = []
    for (a, b), n in zip(zip(P, P[1:]), N): out += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    out.append(P[-1]); full = [(-y, z) for y, z in out] + [(y, z) for y, z in reversed(out[:-1])]
    for _ in range(3): full = [full[0]] + [((full[i-1][0] + 2 * full[i][0] + full[i+1][0]) / 4, (full[i-1][1] + 2 * full[i][1] + full[i+1][1]) / 4) for i in range(1, len(full) - 1)] + [full[-1]]
    return full

def body():
    Z = M["zinc"]; nx = 120; xs = [-2.22 + 4.44 * i / (nx - 1) for i in range(nx)]; S = [section(x) for x in xs]; n = len(S[0])
    vs = [(x, y, z) for x, s in zip(xs, S) for y, z in s]
    fs = [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(nx - 1) for j in range(n - 1)]
    sh = mesh("shell", vs, fs, Z); bm = bmesh.new(); bm.from_mesh(sh.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(sh.data); bm.free()
    so = sh.modifiers.new("so", "SOLIDIFY"); so.thickness = .022; so.offset = -1; bake(sh)
    def cut(o, *c, op="DIFFERENCE"):
        for q in c: boolean(o, q, op)
    side = lambda pts, r, a=-1.2, b=1.2: prism(rounded(pts, r), "y", a, b)
    win_f, win_r = [(-.6, .945), (-.2, 1.235), (.235, 1.325), (.235, .965)], [(.39, .97), (.39, 1.33), (.9, 1.285), (1.16, 1.03)]
    tools = [side(win_f, .05), side(win_r, .06)]
    for x in (-1.39, 1.33): tools.append(cyl(.365, 2.4, (x, 0, .3), Z, "y", 96))
    tools += [prism(rounded([(-.66, 1.03), (.66, 1.03), (.5, 1.315), (-.5, 1.315)], .06), "x", -.97, 0), prism(rounded([(-.6, 1.12), (.6, 1.12), (.47, 1.345), (-.47, 1.345)], .06), "x", 1.02, 1.85)]
    cut(sh, *tools); drop(*tools)
    # near-side doors, bonnet and boot lid are separate panels with a real shut line
    door_f = [(-.8, .31), (-.8, .9), (-.27, 1.29), (.3, 1.385), (.3, .31)]; door_r = [(.33, .31), (.33, 1.385), (.95, 1.335), (1.25, 1.0), (1.02, .72), (.9, .31)]
    hood = [(-2.06, -.6), (-1.0, -.74), (-1.0, .74), (-2.06, .6)]; boot = [(1.76, -.68), (2.17, -.62), (2.17, .62), (1.76, .68)]
    def shrink(p, d):
        c = (sum(a for a, _ in p) / len(p), sum(b for _, b in p) / len(p)); return [(a + (c[0] - a) / max(.01, math.hypot(c[0] - a, c[1] - b)) * d, b + (c[1] - b) / max(.01, math.hypot(c[0] - a, c[1] - b)) * d) for a, b in p]
    out = {}
    for nm, pts, ax, a, b in (("df", door_f, "y", -1.2, -.3), ("dr", door_r, "y", -1.2, -.3), ("hood", hood, "z", .68, 1.3), ("boot", boot, "z", .9, 1.3)):
        q = copy(sh); c1, c2 = prism(rounded(shrink(pts, .013), .05), ax, a, b), prism(rounded(pts, .05), ax, a, b)
        boolean(q, c1, "INTERSECT"); boolean(sh, c2); drop(c1, c2); out[nm] = q
    # front and rear end panels
    ends = []
    for x, cuts in ((-2.2, [[(-.42, .4), (.42, .4), (.4, .56), (-.4, .56)], [(-.56, .24), (.56, .24), (.56, .35), (-.56, .35)]]), (2.195, [[(-.3, .74), (.3, .74), (.3, .86), (-.3, .86)]])):
        e = prism(section(x), "x", x - .012, x + .012, Z)
        for c in cuts: k = prism(rounded(c, .04), "x", x - .1, x + .1); boolean(e, k); drop(k)
        ends.append(e)
    # structure inside
    D = M["zincdark"]; I = []
    I += [box(3.1, 1.5, .02, (.25, 0, .235), D, .004), box(2.5, .26, .11, (.2, 0, .29), D, .04)]
    for s in (-1, 1): I += [box(1.95, .1, .13, (.02, s * .78, .27), D, .02), box(1.35, .09, .12, (-1.5, s * .42, .42), D, .015), box(1.1, .09, .1, (1.6, s * .45, .4), D, .015), cyl(.13, .2, (-1.39, s * .56, .72), D, "z", 48, .1, .008), cyl(.06, .012, (-1.39, s * .56, .826), M["zinc"], "z", 36), cyl(.12, .2, (1.33, s * .6, .78), D, "z", 48, .09, .008)]
    for x in (-.42, .02, .5, .95): I.append(box(.1, 1.46, .06, (x, 0, .27), D, .012))
    for k in range(9): I.append(box(.9, .02, .012, (-.05 + (k % 3) * .02, -.66 + k * .165, .25), D, .004))
    fw = prism(rounded([(-.78, .26), (.78, .26), (.76, .95), (-.76, .95)], .08), "x", -.96, -.94, D); I.append(fw)
    I += [tube([(-.72, -.74, .86), (-.72, 0, .88), (-.72, .74, .86)], .035, D, smooth_path=False), box(.4, 1.25, .015, (1.5, 0, .99), D, .004), box(.03, 1.3, .45, (1.08, 0, .55), D, .01)]
    for k in range(3): I.append(cyl(.11, .05, (1.5, -.36 + k * .36, .99), D, "z", 36, None, .004))
    for s in (-1, 1):
        I += [tube([(.31, s * .84, .3), (.32, s * .83, .9), (.315, s * .655, 1.29), (.31, s * .6, 1.345)], .035, D), tube([(-.9, s * .78, .9), (-.5, s * .68, 1.15), (-.12, s * .585, 1.315), (.5, s * .575, 1.365), (1.0, s * .57, 1.32), (1.6, s * .62, 1.08)], .022, D)]
        for x in (-1.39, 1.33):
            I.append(lathe([(.355, 0), (.37, 0), (.37, .3), (.355, .3)], D, (x, s * .56 - .15, .3), "y", 72))
    I = [o for o in I if o]
    for x in (-.1, .25, .6, .95): I.append(box(.06, 1.08, .016, (x, 0, interp(TOP, x) - .045), D, .006))
    hand = lambda x, y, z: [box(.16, .018, .022, (x, y, z), M["zincdark"], .008)]
    inner = {"df": [box(.95, .012, .42, (-.26, -.795, .62), D, .02), cyl(.095, .014, (-.5, -.79, .5), M["zinc"], "y", 40)] + hand(.16, -.9, .8), "dr": [box(.52, .012, .42, (.64, -.795, .63), D, .02)] + hand(.95, -.895, .84)}
    s, z = .42, .15 + .045
    cr = [slab(.09, .74, .1, (x, 0, .2), M["board"]) for x in (-.3, .12)] + [prism([(-.34, .15), (.34, .15), (.34, .27), (.27, .27), (.22, .235), (-.22, .235), (-.27, .27), (-.34, .27)], "x", x - .02, x + .02, M["board"]) for x in (-.82, .8)]
    up = .2
    P = [Piece(timber_pallet(2.04, .92, .15)), Piece(cr), scaled(Piece([sh] + ends + I, move=(0, 0, up), span=(.15, 1)), s, z)]
    P += [scaled(Piece([out["df"]] + inner["df"], move=(-.05, -.3, up), span=(.25, 1)), s, z), scaled(Piece([out["dr"]] + inner["dr"], move=(.1, -.3, up), span=(.25, 1)), s, z)]
    P += [scaled(Piece([out["hood"]], move=(-.12, 0, up + .26), span=(.25, 1)), s, z), scaled(Piece([out["boot"]], move=(.14, 0, up + .2), span=(.25, 1)), s, z)]
    return P + crate(2.04, .92, .68, .15, lid_up=.54, brand_size=.11)

# ───────────── door panels ─────────────
def door():
    Z = M["zinc"]; n = 64; vs, fs = [], []
    def yy(x, z):
        b = .055 * (1 - ((z - .3) / .42) ** 2) if z < .6 else .055 * (1 - (.3 / .42) ** 2) - .3 * (z - .6) + .05 * (z - .6) ** 2
        return -(b + .012 * math.exp(-((z - .47 - .02 * x) / .02) ** 2) + .01 * math.exp(-((z - .16) / .03) ** 2) + .015 * (1 - x * x * 3))
    for i in range(n):
        for j in range(n): x, z = -.56 + 1.12 * i / (n - 1), -.02 + 1.1 * j / (n - 1); vs.append((x, yy(x, z), z))
    for i in range(n - 1):
        for j in range(n - 1): fs.append((i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1))
    def sheet(th, off, holes, mat):
        o = mesh("door", [(x, y + off, z) for x, y, z in vs], fs, mat); so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = th; so.offset = 0; bake(o)
        c = prism(rounded([(-.5, .02), (-.52, .6), (-.16, 1.0), (.42, 1.05), (.47, .62), (.45, .02)], .07), "y", -1, 1); boolean(o, c, "INTERSECT"); drop(c)
        for h in holes: boolean(o, h); drop(h)
        return o
    win = lambda: prism(rounded([(-.4, .64), (-.12, .945), (.36, .99), (.4, .65)], .05), "y", -1, 1)
    outer = sheet(.008, 0, [win()], Z)
    holes = [win(), cyl(.085, 2, (-.3, 0, .2), Z, "y", 48), prism(rounded([(-.13, .3), (.2, .3), (.2, .5), (-.13, .5)], .05), "y", -1, 1), prism(rounded([(-.1, .12), (.12, .12), (.1, .23), (-.08, .23)], .03), "y", -1, 1), cyl(.028, 2, (.3, 0, .42), Z, "y", 32), cyl(.028, 2, (.3, 0, .18), Z, "y", 32), cyl(.02, 2, (-.42, 0, .42), Z, "y", 32)]
    inner = sheet(.007, .042, holes, M["zincdark"])
    unit = [outer, inner]
    unit.append(lathe([(.085, 0), (.1, 0), (.1, .007), (.085, .007)], Z, (-.3, yy(-.3, .2) + .052, .2), "y", 64))
    for k, (x, z) in enumerate([(-.45, .14), (-.45, .5), (-.02, .08), (.3, .3), (.36, .52), (.2, .08), (-.2, .56), (.1, .56)]): unit += bolt((x, yy(x, z) + .05, z), "y", .009)
    for z in (.16, .5): unit += [box(.05, .05, .05, (-.5, yy(-.5, z) + .02, z), M["steel"], .008), cyl(.011, .07, (-.53, yy(-.5, z) + .02, z), M["machined"], "z", 20)]
    unit += [box(.15, .016, .024, (.3, yy(.3, .5) - .014, .52), M["gloss"], .007), box(.03, .05, .09, (.455, yy(.45, .4) + .02, .42), M["steel"], .006), tube([(-.46, yy(-.46, .6) + .03, .62), (-.02, yy(0, .6) + .034, .625), (.43, yy(.43, .6) + .03, .63)], .012, M["zincdark"])]
    z0 = .13; s = .78; zb = z0 + .075; N = 8; pitch = .088; y0 = -(N - 1) / 2 * pitch
    P = [Piece(timber_pallet(1.02, .9, z0))]
    rails = []
    for x in (-.27, .27):                                       # slotted rails the panels stand in
        pts = [(-.42, z0), (.42, z0), (.42, z0 + .12)]
        for i in reversed(range(N)): c = y0 + i * pitch; pts += [(c + .03, z0 + .12), (c + .022, z0 + .07), (c - .03, z0 + .07), (c - .036, z0 + .12)]
        pts += [(-.42, z0 + .12)]
        for dx in (-.026, 0, .026): rails.append(prism(pts, "x", x + dx - .012, x + dx + .012, M["board"]))
    P.append(Piece(rails))
    for i in range(N):
        objs = unit if i == 0 else [(lambda c: (link(c), c)[1])(o.copy()) for o in unit]
        y = y0 + i * pitch; k = i / (N - 1)
        p = scaled(Piece(objs, move=(-.5 + 1.0 * k, -.3 * (1 - k) + .05, .06 + .12 * k), span=(.12 + .12 * k, .88 + .12 * k)), s, zb); p.home.y = y; P.append(p)
    bar = []
    for x in (-.1, .2): bar.append(slab(.07, N * pitch + .05, .045, (x, .01, zb + 1.0 * s + .035 + .0 * x), M["board"]))
    P.append(Piece(bar, move=(0, .1, .26), span=(0, .8)))
    return P + crate(1.02, .9, .96, z0, lid_up=.52)

# ───────────── motorcycle ─────────────
def arc(profile, a0, a1, mat, loc, axis="y", segs=48):
    """open lathe: part of a revolution, for mudguards"""
    n = len(profile); vs = []; fs = []
    for i in range(segs + 1):
        a = rad(a0 + (a1 - a0) * i / segs); vs += [(r * math.cos(a), h, r * math.sin(a)) for r, h in profile]
    for i in range(segs):
        for k in range(n - 1): fs.append((i * n + k, (i + 1) * n + k, (i + 1) * n + k + 1, i * n + k + 1))
    o = mesh("arc", vs, fs, mat, smooth_angle=50); m = o.modifiers.new("s", "SOLIDIFY"); m.thickness = .006; o.location = loc; return o

def wheel(x, w, disc_r, disc_sides):
    z = .31; R = .31; o = []
    tr = [(R - .075 + .0, -w * .42)] + [(R - .055 + .055 * math.cos(rad(a)), w * .5 * math.sin(rad(a))) for a in range(-80, 81, 10)] + [(R - .075, w * .42), (R - .075, -w * .42)]
    o.append(lathe(tr, M["rubber"], (x, 0, z), "y", 120, 60))
    for i in range(44):
        a = 2 * math.pi * i / 44
        for s in (-1, 1): o.append(box(.0065, w * .3, .009, (x + (R - .006) * math.cos(a + s * .03), s * w * .2, z + (R - .006) * math.sin(a + s * .03)), M["plastic"], .001, (0, -a + rad(90), s * rad(28))))
    o.append(lathe([(R - .078, -w * .44), (R - .07, -w * .44), (R - .07, -w * .38), (R - .095, -w * .3), (R - .1, 0), (R - .095, w * .3), (R - .07, w * .38), (R - .07, w * .44), (R - .078, w * .44), (R - .115, w * .3), (R - .118, 0), (R - .115, -w * .3), (R - .078, -w * .44)], M["gloss"], (x, 0, z), "y", 120))
    o.append(lathe([(.012, -.06), (.045, -.06), (.048, -.05), (.036, -.03), (.036, .03), (.048, .05), (.045, .06), (.012, .06)], M["gloss"], (x, 0, z), "y", 64))
    for i in range(5):
        for d in (-.13, .13):
            a = 2 * math.pi * i / 5 + d; a2 = 2 * math.pi * i / 5 + d * 1.75; r0, r1 = .036, R - .1
            o.append(tube([(x + r0 * math.cos(a), 0, z + r0 * math.sin(a)), (x + (r0 + r1) / 2 * math.cos((a + a2) / 2), 0, z + (r0 + r1) / 2 * math.sin((a + a2) / 2)), (x + r1 * math.cos(a2), 0, z + r1 * math.sin(a2))], .0115, M["gloss"]))
    for s in disc_sides:
        y = s * .062; o += [lathe([(disc_r - .05, -.0025), (disc_r, -.0025), (disc_r, .0025), (disc_r - .05, .0025), (disc_r - .05, -.0025)], M["chrome"], (x, y, z), "y", 128), lathe([(.034, -.003), (.07, -.003), (.07, .003), (.034, .003)], M["gold"], (x, y, z), "y", 72)]
        for i in range(36): a = 2 * math.pi * i / 36; rr = disc_r - .014 - (i % 3) * .011; o.append(cyl(.0042, .0062, (x + rr * math.cos(a), y, z + rr * math.sin(a)), M["plastic"], "y", 12))
        for i in range(8): a = 2 * math.pi * i / 8; o.append(tube([(x + .066 * math.cos(a), y, z + .066 * math.sin(a)), (x + (disc_r - .046) * math.cos(a + .25), y, z + (disc_r - .046) * math.sin(a + .25))], .0052, M["gold"], smooth_path=False))
    return o

def bike():
    red, blk, st = M["red"], M["gloss"], M["machined"]; G = {k: [] for k in ("front", "rear", "frame", "engine", "tank", "seat", "exhaust", "bars")}
    fx, rx = -.72, .7
    f = G["front"]; f += wheel(fx, .12, .15, (-1, 1))
    ax, hx, hz = (fx, .31), -.45, .93
    for s in (-1, 1):
        y = s * .095; d = Vector((hx - fx, 0, hz - .31)); p = lambda t: (fx + d.x * t, y, .31 + d.z * t)
        f += [tube([p(-.02), p(.48)], .0285, blk, smooth_path=False), tube([p(.46), p(1.06)], .0225, M["gold"], smooth_path=False), tube([p(.45), p(.5)], .0315, blk, smooth_path=False), box(.06, .03, .07, (fx + .0, y, .31), blk, .01), cyl(.013, .03, (fx, y + s * .015, .31), st, "y", 6)]
        f += [box(.055, .04, .1, (fx + .135, s * .078, .37), M["gold"], .012), cyl(.014, .008, (fx + .135, s * .1, .39), st, "y", 24), cyl(.014, .008, (fx + .135, s * .1, .35), st, "y", 24), tube([(fx + .14, s * .09, .42), (fx + .16, s * .11, .6), (hx - .0, s * .1, .86)], .0045, M["rubber"])]
    f.append(arc([(.333, -.066), (.342, -.05), (.348, 0), (.342, .05), (.333, .066)], 40, 150, blk, (fx, 0, .31)))
    for t in (.82, 1.02): c = (fx + (hx - fx) * t, 0, .31 + (hz - .31) * t); f.append(box(.07, .25, .028, c, blk, .01, (0, -math.atan2(hz - .31, hx - fx) + rad(90) + rad(0), 0)))
    f += [lathe([(0, 0), (.05, .004), (.082, .03), (.094, .07), (.096, .085), (.088, .09), (0, .09)], blk, (hx - .075, 0, .9), "-x", 80), lathe([(.084, 0), (.097, 0), (.099, .012), (.09, .018), (.084, .012)], M["chrome"], (hx - .16, 0, .9), "-x", 96), lathe([(0, .012), (.045, .01), (.085, 0)], M["lampglass"], (hx - .165, 0, .9), "-x", 72), lathe([(0, -.04), (.04, -.03), (.08, .0)], M["chrome"], (hx - .165, 0, .9), "-x", 72)]
    f += [cyl(.032, .025, (hx - .145, 0, .9), M["white"], "x", 40)]
    b = G["bars"]
    b.append(tube([(hx + .12, -.36, 1.03), (hx + .07, -.24, 1.05), (hx + .02, -.1, 1.0), (hx + .02, .1, 1.0), (hx + .07, .24, 1.05), (hx + .12, .36, 1.03)], .0115, blk))
    for s in (-1, 1):
        b += [tube([(hx + .085, s * .265, 1.047), (hx + .125, s * .385, 1.029)], .0175, M["rubber"], smooth_path=False), cyl(.018, .02, (hx + .128, s * .395, 1.028), st, "y", 32), box(.04, .035, .035, (hx + .07, s * .23, 1.05), blk, .008), tube([(hx + .045, s * .225, 1.045), (hx + .03, s * .3, 1.04), (hx + .065, s * .37, 1.025)], .0055, st)]
        b += [tube([(hx + .07, s * .22, 1.06), (hx + .04, s * .27, 1.16), (hx + .05, s * .31, 1.2)], .0055, blk), loft([(hx + .035, s * .32, 1.215, .03, .018), (hx + .042, s * .32, 1.215, .06, .034), (hx + .056, s * .32, 1.215, .062, .036), (hx + .062, s * .32, 1.215, .05, .028)], blk, 24, 1, 2.6)]
        b.append(box(.03, .03, .03, (hx + .02, s * .05, .985), blk, .006))
    b += [lathe([(0, 0), (.052, 0), (.055, .01), (.055, .035), (.048, .04), (0, .038)], blk, (hx - .015, 0, 1.0), "z", 64), lathe([(0, .0), (.044, .0)], M["white"], (hx - .015, 0, 1.0405), "z", 48)]
    fr = G["frame"]
    for s in (-1, 1):
        A, B, C, D_, E = (-.4, s * .035, .86), (-.36, s * .04, .72), (.2, s * .13, .66), (.22, s * .12, .42), (.78, s * .085, .86)
        fr += [tube([A, (-.1, s * .13, .84), C], .016, red), tube([B, (-.1, s * .145, .6), D_], .016, red), tube([C, D_], .016, red, smooth_path=False), tube([C, (.5, s * .11, .79), E], .0125, red), tube([D_, (.45, s * .11, .62), (.6, s * .095, .815)], .0115, red)]
        for t in ((-.28, .7, -.16, .85), (-.16, .85, -.04, .605), (-.04, .605, .08, .755)): fr.append(tube([(t[0], s * .105, t[1] if t[0] < -.2 else t[1]), (t[2], s * .13, t[3])], .0095, red, smooth_path=False))
        fr += [box(.07, .025, .09, (.22, s * .125, .42), M["alu"], .01), cyl(.02, .02, (.22, s * .145, .42), st, "y", 6), box(.09, .03, .012, (.2, s * .19, .33), M["alu"], .004), tube([(.2, s * .13, .35), (.2, s * .25, .33)], .009, blk, smooth_path=False)]
    fr.append(cyl(.035, .15, (-.41, 0, .83), red, "z", 48, None, .003)); fr[-1].rotation_euler = (0, rad(-23), 0)
    fr += [cyl(.018, .24, (.4, .02, .63), M["alu"], "z", 32), cyl(.03, .04, (.43, .02, .73), M["gold"], "z", 40)]; fr[-2].rotation_euler = (0, rad(22), 0)
    sp = [(.36 + .0011 * i + .04 * math.cos(i * .42), .02 + .04 * math.sin(i * .42), .53 + .0021 * i) for i in range(95)]; fr.append(tube(sp, .0065, red, res=2, smooth_path=False))
    e = G["engine"]
    e += [loft([(-.2, 0, .36, .09, .07), (-.17, 0, .36, .125, .11), (-.02, 0, .37, .14, .125), (.12, 0, .4, .135, .12), (.2, 0, .42, .11, .085), (.23, 0, .42, .07, .05)], M["alu"], 32, 2, 3.4)]
    for s in (-1, 1):
        e += [lathe([(0, 0), (.06, 0), (.066, -.006), (.098, -.006), (.108, -.014), (.112, -.03), (.112, -.05), (0, -.05)], M["alu"] if s > 0 else M["iron"], (.04, s * .19, .375), "y" if s > 0 else "-y", 96), lathe([(0, 0), (.05, 0), (.07, -.008), (.076, -.03), (0, -.03)], M["iron"] if s > 0 else M["alu"], (-.115, s * .165, .35), "y" if s > 0 else "-y", 80)]
        e += bolt_ring((.04, s * .179, .375), .102, 9, "y" if s > 0 else "-y", .0065) + bolt_ring((-.115, s * .157, .35), .07, 6, "y" if s > 0 else "-y", .0055)
    tl = rad(-18); V = Vector((math.sin(tl), 0, math.cos(tl))); base = Vector((-.1, 0, .47))
    for i in range(11): e.append(box(.2 - .0 * i, .23, .0055, base + V * (.012 + i * .0165), M["alu"], .0022, (0, tl, 0)))
    e += [box(.15, .18, .2, base + V * .09, M["iron"], .02, (0, tl, 0)), box(.2, .25, .07, base + V * .225, M["alu"], .014, (0, tl, 0)), box(.17, .22, .04, base + V * .275, blk, .014, (0, tl, 0))]
    for y in (-.07, .07): e += bolt(tuple(base + V * .298 + Vector((0, y, 0))), "z", .009) + [tube([tuple(base + V * .29 + Vector((0, y * .6, 0))), (-.12, y * .9, .8), (.0, y, .78)], .0055, M["rubber"])]
    e += [box(.03, .3, .22, (-.33, 0, .58), M["plastic"], .006, (0, rad(-12), 0))] + [box(.034, .27, .003, (-.332 - .0021 * i + .02, 0, .49 + i * .0105), M["alu"], 0, (0, rad(-12), 0)) for i in range(18)]
    for y in (-.06, .06): e += [cyl(.03, .09, (.05, y, .7), M["alu"], "x", 40, None, .003), cyl(.038, .07, (.12, y, .705), M["rubber"], "x", 40, .045, .003)]
    t = G["tank"]
    t += [loft([(-.36, 0, .885, .05, .03), (-.33, 0, .895, .095, .062), (-.22, 0, .92, .145, .092), (-.08, 0, .925, .155, .096), (.06, 0, .905, .135, .08), (.16, 0, .88, .095, .052), (.2, 0, .868, .06, .03)], red, 32, 3, 2.5), lathe([(0, .016), (.028, .016), (.034, .012), (.036, 0), (.046, -.002), (.046, -.008), (0, -.008)], M["chrome"], (-.2, 0, 1.012), "z", 64)]
    for s in (-1, 1): t.append(box(.2, .004, .05, (-.12, s * .153, .92), M["gloss"], .002))
    q = G["seat"]
    q += [loft([(.17, 0, .85, .07, .028), (.22, 0, .855, .105, .036), (.38, 0, .85, .125, .038), (.52, 0, .875, .115, .036), (.68, 0, .915, .09, .03), (.76, 0, .93, .05, .016)], M["rubber"], 28, 2, 2.8), loft([(.4, 0, .81, .09, .03), (.5, 0, .825, .115, .04), (.68, 0, .875, .1, .042), (.82, 0, .915, .065, .03), (.88, 0, .925, .035, .014)], red, 28, 2, 2.8), box(.02, .09, .026, (.872, 0, .91), M["red"], .008), tube([(.8, 0, .88), (.92, 0, .74), (.94, 0, .62)], .011, blk), box(.006, .17, .1, (.945, 0, .62), M["white"], .003)]
    r = G["rear"]; r += wheel(rx, .17, .12, (1,))
    for s in (-1, 1): r += [tube([(.22, s * .1, .42), (.44, s * .125, .385), (rx + .03, s * .115, .31)], .026, M["alu"]), box(.11, .02, .06, (rx + .02, s * .125, .31), M["alu"], .008), cyl(.016, .03, (rx, s * .14, .31), st, "y", 6)]
    r += [box(.1, .2, .05, (.36, 0, .395), M["alu"], .012), lathe([(.04, -.003), (.115, -.003), (.115, .003), (.04, .003)], st, (rx, -.085, .31), "y", 96)]
    for i in range(40): a = 2 * math.pi * i / 40; r.append(box(.009, .005, .008, (rx + .118 * math.cos(a), -.085, .31 + .118 * math.sin(a)), st, .0015, (0, -a, 0)))
    ch = [(.2, -.085, .372)] + [(rx + .122 * math.cos(rad(a)), -.085, .31 + .122 * math.sin(rad(a))) for a in range(100, -101, -12)] + [(.2, -.085, .46)][:0] + [(.2, -.085, .468 - .096)]
    top = [(.2 + (rx - .02 - .2) * k / 30, .455 - .025 * k / 30) for k in range(31)]; bot = [(.2 + (rx - .02 - .2) * k / 30, .365 - .175 * k / 30) for k in range(31)]
    for k, (a, b_) in enumerate(top + bot): r.append(box(.0125, .012 if k % 2 else .0075, .0105, (a, -.085, b_), M["iron"] if k % 2 else st, .002))
    for i in range(16): a = rad(92 - i * 12.5); r.append(box(.0105, .012 if i % 2 else .0075, .0135, (rx + .122 * math.cos(a), -.085, .31 + .122 * math.sin(a)), M["iron"] if i % 2 else st, .002, (0, -a, 0)))
    r.append(arc([(.335, -.08), (.345, -.05), (.348, 0), (.345, .05), (.335, .08)], 60, 125, blk, (rx, 0, .31)))
    x = G["exhaust"]
    for y in (-.06, .06): x.append(tube([(-.24, y, .68), (-.32, y, .62), (-.33, y * 1.1, .42), (-.22, y, .26), (0, y * .6 - .03, .215), (.2, -.09, .22)], .0195, M["copper"], res=18))
    x += [tube([(.18, -.09, .22), (.32, -.14, .25), (.42, -.185, .31)], .026, M["machined"]), lathe([(0, 0), (.03, 0), (.036, .012), (.052, .05), (.055, .07), (.055, .36), (.05, .38), (.03, .4), (.026, .42), (.02, .42), (.02, .38)], M["iron"], (.4, -.185, .3), "x", 80), lathe([(.056, 0), (.058, .002), (.058, .02), (.056, .022)], M["chrome"], (.5, -.187, .342), "x", 80)]
    x[-2].rotation_euler = (0, rad(90 - 24), 0); x[-1].rotation_euler = (0, rad(90 - 24), 0); x[-1].location = (.4 + .1 * math.cos(rad(24)), -.185, .3 + .1 * math.sin(rad(24)))
    x.append(box(.2, .004, .05, (.62, -.243, .405), M["plastic"], .002, (0, rad(-24), 0)))
    s, z0 = .6, .13; z = z0 + .012; mv = dict(front=(-.2, 0, .16), rear=(.2, 0, .12), frame=(0, 0, .2), engine=(0, -.26, .14), tank=(-.03, 0, .42), seat=(.12, 0, .34), exhaust=(.03, -.34, .06), bars=(-.2, 0, .34))
    P = [Piece(timber_pallet(1.46, .64, z0))]
    ch = []
    for wx in (fx * s, rx * s):
        for d in (-1, 1): ch.append(prism([(wx + d * .075, z0), (wx + d * .2, z0), (wx + d * .2, z0 + .05), (wx + d * .155, z0 + .075)], "y", -.12, .12, M["board"]))
    P.append(Piece(ch)); P += [scaled(Piece(G[k], move=mv[k], span=(.15, 1)), s, z) for k in G]
    return P + crate(1.46, .64, .82, z0, lid_up=.52)
