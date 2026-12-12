"""More automotive packs, built the way Econovus packs them in the animations on econovus.co.in/heavy-duty-export-packaging.
Used by families.py: wheels crank block fender windshield seat bumper skid"""
from families_kit import *
from families_parts import axle_core
from families_vehicles import section, scaled, interp

def inst(objs, loc=(0, 0, 0), rz=0):
    """linked copies of a part that was modelled at the origin"""
    e = []; c, s = math.cos(rz), math.sin(rz)
    for o in objs:
        n = o.copy(); link(n); x, y, z = o.location; n.location = (loc[0] + x * c - y * s, loc[1] + x * s + y * c, loc[2] + z)
        if rz: n.rotation_euler = (Euler((0, 0, rz)).to_matrix() @ o.rotation_euler.to_matrix()).to_euler()
        e.append(n)
    return e

def hide(objs):
    for o in objs: o.hide_render = True; o.location = (0, 0, -50)

def extra():
    M["ecoat"] = cast("ecoat", "#3a3f7a", .34, .25, 260, .05, .06); M["glassgreen"] = principled("glassgreen", hexc("#5fa79b"), .04, 0, Alpha=.5, Clearcoat=1, Specular=.8)
    M["fabric"] = cast("fabric", "#34383b", .9, 0, 520, .5, .05); M["leather"] = cast("leather", "#8d9195", .5, 0, 420, .16, .06); M["orangeboard"] = kraft("orangeboard", "#b5682c", "#8e4c1c", 150, .12)
    M["skidblue"] = cast("skidblue", "#2c7f86", .4, .3, 240, .08)

def edge_rail(L, slots, y0, pitch, x, z0, h=.12, w=.06, deep=.05, mat="board"):
    """slotted board rail running along y"""
    pts = [(-L / 2, z0), (L / 2, z0), (L / 2, z0 + h)]
    for i in reversed(range(slots)): c = y0 + i * pitch; pts += [(c + w / 2, z0 + h), (c + w * .32, z0 + h - deep), (c - w * .32, z0 + h - deep), (c - w / 2, z0 + h)]
    pts += [(-L / 2, z0 + h)]
    return [prism(pts, "x", x + d - .011, x + d + .011, M[mat]) for d in (-.024, 0, .024)]

# ───────────── alloy wheels ─────────────
def rim():
    R, w = .2, .165; A = M["machined"]
    o = [lathe([(R - .012, 0), (R, 0), (R, .012), (R - .018, .02), (R - .03, .05), (R - .03, .1), (R - .012, w - .016), (R, w - .01), (R, w), (R - .012, w), (R - .02, w - .02), (R - .039, .1), (R - .039, .05), (R - .027, .02), (R - .012, 0)], A, (0, 0, 0), "z", 128, 40)]
    o += [lathe([(.016, .098), (.052, .098), (.056, .112), (.05, .128), (.03, .131), (.028, .124), (.016, .124), (.016, .098)], M["gloss"], (0, 0, 0), "z", 64), lathe([(0, .118), (.016, .118), (.0165, .126), (.012, .129), (0, .129)], M["limesolid"], (0, 0, 0), "z", 40)]
    for i in range(5):
        a = 2 * math.pi * i / 5; o.append(cyl(.0052, .004, (.039 * math.cos(a + .6), .039 * math.sin(a + .6), .13), M["plastic"], "z", 16))
        for d in (-.16, .16):
            s = loft([(.036, 0, .112, .012, .013), (.08, 0, .118, .0105, .0135), (.12, 0, .127, .0105, .013), (.15, 0, .14, .013, .011), (.172, 0, .147, .018, .008)], M["gloss"], 14, 1, 3); s.rotation_euler = (0, 0, a + d); o.append(s)
            e = tube([(.05, 0, .1262), (.12, 0, .1405), (.162, 0, .1545)], .0016, A); e.rotation_euler = (0, 0, a + d); o.append(e)
    return o

def wheels():
    z0 = .13; W = .94; P = [Piece(timber_pallet(W, W, z0))]; r = rim(); h = .168; z = z0
    tray = [slab(W, W, .012, (0, 0, z + .006))] + [slab(W, .014, .07, (0, s * (W / 2 - .007), z + .035)) for s in (-1, 1)] + [slab(.014, W, .07, (s * (W / 2 - .007), 0, z + .035)) for s in (-1, 1)]
    P.append(Piece(tray)); f = [brandlogo((-.17, -W / 2 - .0012, z + .014), None, .34 / 5.2)]; P.append(Piece(f)); z += .013
    for k in range(3):
        g = []
        for sx in (-1, 1):
            for sy in (-1, 1): g += inst(r, (sx * .212, sy * .212, z), .3 * k + sx * .2)
        P.append(Piece(g, move=(0, 0, .12 + .34 * k), span=(.05 + .08 * (2 - k), .75 + .08 * (2 - k)))); z += h
        P.append(Piece([slab(W - .02, W - .02, .012, (0, 0, z + .006))], move=(0, 0, .27 + .34 * k), span=(.05 + .08 * (2 - k), .75 + .08 * (2 - k)))); z += .013
    hide(r); s = []
    for x in (-.21, .21): s += strap(x, z0 - .03, z - z0 + .034, W + .004, M["green"])
    for q in list(s):                                            # second pair runs the other way
        n = q.copy(); link(n); x, y, zz = q.location; n.location = (-y, x, zz + .003); n.rotation_euler = (0, 0, rad(90)); s.append(n)
    P.append(Piece(s, move=(0, 0, 1.28), span=(0, .7))); return P

# ───────────── crankshafts ─────────────
def crankshaft():
    """along y, centred"""
    o = []; y = -.235; J = M["machined"]; I = M["iron"]
    o += [cyl(.013, .05, (0, y - .022, 0), J, "y", 40), cyl(.019, .014, (0, y - .004, 0), I, "y", 40)]
    for i in range(4):
        up = 1 if i in (0, 3) else -1; o.append(cyl(.0235, .022, (0, y + .012, 0), J, "y", 48)); y += .024
        for j in (0, 1):
            yy = y + .007 + j * .04; pts = []
            for a in range(-110, 111, 11): pts.append((.052 * math.sin(rad(a)), -up * .052 * math.cos(rad(a))))
            pts += [(-.024 * 1, up * .03), (-.02, up * .048), (.02, up * .048), (.024, up * .03)]
            w = prism([(p[0], p[1]) for p in pts], "y", yy - .0065, yy + .0065, I); m = w.modifiers.new("b", "BEVEL"); m.width = .0025; m.segments = 2; m.limit_method = "ANGLE"; o.append(w)
        o.append(cyl(.0195, .03, (0, y + .027, up * .031), J, "y", 48)); y += .054
    o += [cyl(.0235, .022, (0, y + .012, 0), J, "y", 48), lathe([(0, 0), (.034, 0), (.036, .003), (.036, .013), (.034, .016), (0, .016)], J, (0, y + .023, 0), "y", 72)] + bolt_ring((0, y + .04, 0), .024, 6, "y", .0035)
    return o

def crank():
    z0 = .13; L, W, H = 1.22, .74, .6; P = [Piece(timber_pallet(L, W, z0))]; c = crankshaft(); n = 9; pitch = .122; x0 = -(n - 1) / 2 * pitch; z = z0 + .02
    for k in range(2):
        rails = []
        for y in (-.19, 0, .19):                                 # slotted cross rails, one notch per crankshaft
            pts = [(-L / 2 + .03, z), (L / 2 - .03, z), (L / 2 - .03, z + .17)]
            for i in reversed(range(n)): x = x0 + i * pitch; pts += [(x + .03, z + .17), (x + .026, z + .105), (x - .026, z + .105), (x - .03, z + .17)]
            pts += [(-L / 2 + .03, z + .17)]; rails.append(prism(pts, "y", y * 1.02 - .009, y * 1.02 + .009, M["board"]))
        m = .16 + .46 * k; sp = (.1 + .1 * (1 - k), .85 + .1 * (1 - k)); P.append(Piece(rails, move=(0, 0, m), span=sp))
        P.append(Piece([o for i in range(n) for o in inst(c, (x0 + i * pitch, 0, z + .132))], move=(0, 0, m + .17), span=sp)); z += .25
        P.append(Piece([slab(L - .06, W - .06, .012, (0, 0, z - .035))], move=(0, 0, m + .32), span=sp))
    hide(c); return P + crate(L, W, H, z0, lid_up=1.1)

# ───────────── engine blocks ─────────────
def blockpart():
    A = M["iron"]; J = M["machined"]; b = box(.42, .22, .235, (0, 0, .1175), A, .012); bake(b)
    cut = [cyl(.041, .3, (-.144 + i * .096, 0, .16), J, "z", 64) for i in range(4)] + [box(.39, .16, .1, (0, 0, .03), A, 0)]
    for c in cut: boolean(b, c)
    drop(*cut); o = [b, box(.428, .232, .012, (0, 0, .236), J, .002)]; d = o[1]; bake(d)
    for i in range(4): c = cyl(.041, .1, (-.144 + i * .096, 0, .236), J, "z", 64); boolean(d, c); drop(c)
    for i in range(4): o += [lathe([(.0385, 0), (.0415, 0), (.0415, .15), (.0385, .15), (.0385, 0)], J, (-.144 + i * .096, 0, .0935), "z", 72)]
    for i in range(5):
        for s in (-1, 1): o += [cyl(.0062, .003, (-.192 + i * .096, s * .07, .2425), M["plastic"], "z", 16), cyl(.011, .0025, (-.192 + i * .096, s * .095, .2425), M["plastic"], "z", 20)]
    for i in range(8):
        for s in (-1, 1): o.append(box(.008, .012, .2, (-.185 + i * .053, s * .115, .115), A, .003))
    for s in (-1, 1):
        o += [box(.41, .01, .008, (0, s * .114, h), A, .003) for h in (.07, .13, .19)] + [lathe([(0, 0), (.019, 0), (.021, .004), (.026, .004), (.026, 0)], J, (-.13 + i * .13, s * .121, .16), "-y" if s < 0 else "y", 40) for i in range(3)]
    o += [lathe([(.03, 0), (.052, 0), (.052, .008), (.03, .008)], J, (-.212, 0, .07), "-x", 64), box(.02, .26, .05, (.205, 0, .03), A, .006)] + bolt_ring((-.214, 0, .07), .062, 6, "-x", .005) + bolt((-.213, .07, .18), "-x", .009)
    return o

def block():
    z0 = .13; L, W, H = 1.12, .86, .7; P = [Piece(timber_pallet(L, W, z0))]; b = blockpart(); z = z0 + .015
    for k in range(2):
        m = .14 + .52 * k; sp = (.1 + .1 * (1 - k), .85 + .1 * (1 - k))
        P.append(Piece([slab(L - .06, W - .06, .012, (0, 0, z + .0))], move=(0, 0, m), span=sp))
        g = [slab(.016, W - .07, .24, (0, 0, z + .13))] + [slab(L - .07, .016, .24, (0, 0, z + .13))] + [slab(.05, W - .08, .06, (sx * .27 + d, 0, z + .04)) for sx in (-1, 1) for d in (-.13, .13)]
        P.append(Piece(g, move=(0, 0, m + .02), span=sp)); P.append(Piece([o for sx in (-1, 1) for sy in (-1, 1) for o in inst(b, (sx * .268, sy * .205, z + .072), 0 if sx < 0 else math.pi)], move=(0, 0, m + .2), span=sp)); z += .335
    hide(b); return P + crate(L, W, H, z0, lid_up=1.18)

# ───────────── fenders ─────────────
def fenderpart():
    nx = 60; xs = [-2.02 + 1.22 * i / (nx - 1) for i in range(nx)]; S = [section(x) for x in xs]; n0, n1 = 2, 34
    vs = [(x + 1.4, y + .86, z - .3) for x, s in zip(xs, S) for y, z in s[n0:n1]]; n = n1 - n0
    o = mesh("fender", vs, [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(nx - 1) for j in range(n - 1)], M["ecoat"])
    so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = .012; so.offset = 0; bake(o)
    a = cyl(.375, 3, (.01, 0, .0), M["ecoat"], "y", 96); boolean(o, a); drop(a)
    t = prism(rounded([(-.62, .1), (-.5, .62), (.1, .72), (.52, .74), (.56, .02), (.38, -.02), (-.4, -.02)], .05), "y", -2, 2); boolean(o, t, "INTERSECT"); drop(t)
    f = [o, tube([(.385 * math.cos(rad(a)) + .01, -.005 + .03, .385 * math.sin(rad(a))) for a in range(20, 161, 10)], .011, M["ecoat"]), box(.05, .02, .12, (.52, .05, .3), M["ecoat"], .005), box(.16, .05, .012, (.1, .18, .64), M["ecoat"], .004)]
    return f + bolt((.1, .18, .65), "z", .012)

def fender():
    z0 = .13; L, W, H = 1.12, .96, .72; P = [Piece(timber_pallet(L, W, z0))]; f = fenderpart(); s = .8; n = 8; pitch = .1; y0 = -(n - 1) / 2 * pitch; zb = z0 + .075
    P.append(Piece(edge_rail(W - .08, n, y0, pitch, -.3, z0, .11, .05) + edge_rail(W - .08, n, y0, pitch, .33, z0, .11, .05)))
    P.append(Piece([box(.05, W - .1, .05, (.02, 0, z0 + .33), M["rubber"], .008)]))
    for i in range(n):
        k = i / (n - 1); g = inst(f); p = scaled(Piece(g, move=(-.42 + .9 * k, -.34 * (1 - k) + .06, .1 + .12 * k), span=(.12 + .1 * k, .88 + .12 * k)), s, zb); p.home.y = y0 + i * pitch - .03; P.append(p)
    P.append(Piece([slab(.07, W - .08, .05, (x, 0, zb + .72 * s + .02)) for x in (-.05, .25)], move=(0, .1, .3), span=(0, .8)))
    hide(f); return P + crate(L, W, H, z0, lid_up=.62)

# ───────────── windshield ─────────────
def windshield():
    z0 = .1; L, W, H = 1.36, .3, .86; P = [Piece(timber_pallet(L, W, z0))]; z = z0 + .09; nu, nv = 48, 24; vs = []
    hw = lambda v: .6 - .11 * v - .02 * (2 * v - 1) ** 2; yy = lambda u, v: -.055 + .085 * u * u + .02 * math.sin(v * math.pi)
    for i in range(nu + 1):
        u = -1 + 2 * i / nu
        for j in range(nv + 1): v = j / nv; vs.append((u * hw(v), yy(u, v), z + v * .66 - .03 * u * u * (1 - v) + .02 * (1 - u * u) * v))
    fs = [(i * (nv + 1) + j, (i + 1) * (nv + 1) + j, (i + 1) * (nv + 1) + j + 1, i * (nv + 1) + j + 1) for i in range(nu) for j in range(nv)]
    g = mesh("glass", vs, fs, M["glassgreen"], smooth_angle=60); m = g.modifiers.new("s", "SOLIDIFY"); m.thickness = .007
    idx = lambda i, j: vs[i * (nv + 1) + j]; ring = [idx(i, 0) for i in range(0, nu + 1, 2)] + [idx(nu, j) for j in range(2, nv, 2)] + [idx(i, nv) for i in range(nu, -1, -2)] + [idx(0, j) for j in range(nv - 2, 0, -2)]
    gl = [g, tube(ring, 0, M["gloss"], cyclic=True, smooth_path=False, flat=(.013, .0045)), box(.05, .03, .07, (0, yy(0, 1) + .022, z + .6), M["plastic"], .008), cyl(.012, .03, (0, yy(0, 1) + .04, z + .58), M["plastic"], "y", 24)]
    P.append(Piece(gl, move=(0, 0, .52), span=(.12, .95)))
    P.append(Piece([box(.17, W - .06, .1, (x, 0, z0 + .05), M["foam"], .01) for x in (-.46, .46)] + [slab(.1, W - .06, .09, (x, 0, z0 + .045)) for x in (-.14, .14)]))
    P.append(Piece([box(.2, W - .06, .085, (x, 0, z0 + H - .06), M["foam"], .01) for x in (-.4, 0, .4)], move=(0, 0, 1.0), span=(0, .85)))
    P.append(Piece([box(.05, W - .06, .42, (s * .645, 0, z0 + .42), M["foam"], .008) for s in (-1, 1)], move=(0, 0, .0)))
    return P + crate(L, W, H, z0, lid_up=1.28)

# ───────────── seat ─────────────
def seatpart():
    F, Lr, B = M["fabric"], M["leather"], M["plastic"]; o = []
    o += [loft([(-.27, 0, .3, .17, .035), (-.25, 0, .31, .2, .06), (-.12, 0, .315, .2, .07), (.08, 0, .3, .195, .07), (.22, 0, .285, .18, .06), (.25, 0, .28, .15, .035)], F, 28, 2, 3)]
    for s in (-1, 1): o.append(loft([(-.25, s * .215, .315, .04, .035), (-.2, s * .225, .325, .055, .075), (.0, s * .228, .33, .058, .085), (.2, s * .222, .32, .05, .075), (.25, s * .215, .31, .035, .04)], Lr, 24, 2, 2.6))
    for i in range(4): o.append(tube([(-.2 + i * .11, -.165, .378 - .002 * i), (-.2 + i * .11, 0, .384 - .003 * i), (-.2 + i * .11, .165, .378 - .002 * i)], .0032, M["gloss"]))
    back = [loft([(-.02, 0, 0, .15, .04), (.02, 0, 0, .185, .065), (.2, 0, -.005, .19, .07), (.4, 0, .0, .185, .062), (.55, 0, .012, .15, .05), (.6, 0, .016, .1, .03)], F, 28, 2, 3)]
    for s in (-1, 1): back.append(loft([(0, s * .2, .02, .035, .035), (.06, s * .215, .035, .05, .075), (.28, s * .22, .035, .052, .08), (.46, s * .195, .03, .045, .06), (.55, s * .165, .025, .03, .035)], Lr, 24, 2, 2.6))
    for i in range(4): back.append(tube([(.09 + i * .11, -.155, .064), (.09 + i * .11, 0, .071), (.09 + i * .11, .155, .064)], .0032, M["gloss"]))
    back += [loft([(.655, 0, .02, .09, .02), (.67, 0, .022, .12, .042), (.76, 0, .024, .125, .05), (.82, 0, .022, .1, .032)], F, 24, 2, 2.8)] + [cyl(.0065, .12, (.62, s * .06, .02), M["chrome"], "x", 16) for s in (-1, 1)] + [box(.42, .34, .02, (.28, 0, -.062), B, .009)]
    a = rad(-100); R = Euler((0, a, 0)).to_matrix(); piv = Vector((.2, 0, .33))
    for q in back: q.location = piv + R @ Vector(q.location); q.rotation_euler = (R @ q.rotation_euler.to_matrix()).to_euler()
    o += back
    for s in (-1, 1):
        o += [box(.5, .03, .035, (0, s * .17, .185), M["iron"], .005), box(.56, .045, .018, (.0, s * .17, .16), M["steel"], .004), box(.34, .016, .09, (.02, s * .245, .25), B, .01), box(.05, .03, .06, (-.2, s * .17, .215), M["iron"], .005), box(.05, .03, .06, (.18, s * .17, .215), M["iron"], .005), cyl(.035, .02, (.2, s * .262, .31), B, "y", 40, None, .004)]
        o += bolt((-.24, s * .17, .172), "z", .009) + bolt((.24, s * .17, .172), "z", .009)
    return o

def seat():
    z0 = .13; L, W, H = .84, .7, 1.12; s = .95; P = [Piece(timber_pallet(L, W, z0))]
    P.append(Piece([slab(L - .06, W - .06, .012, (0, 0, z0 + .006))] + [slab(.05, W - .08, .12, (x, 0, z0 + .07)) for x in (-.24, .0, .2)], move=(0, 0, .08), span=(.15, .9)))
    P.append(scaled(Piece(seatpart(), move=(0, 0, .3), span=(.15, 1)), s, z0 - .012)); return P + crate(L, W, H, z0, lid_up=.62)

# ───────────── bumpers ─────────────
def bumperpart():
    nu, nv = 110, 30; vs = []
    prof = [(0, .03), (.12, .012), (.3, -.004), (.42, .004), (.55, .0), (.72, .02), (.88, .045), (1, .075)]
    for i in range(nu + 1):
        u = -1 + 2 * i / nu; a = abs(u)
        for j in range(nv + 1): v = j / nv; z = v * (.46 - .09 * a ** 3); vs.append((u * .86 - .035 * math.copysign(a ** 6, u), .36 * a ** 4.2 + interp(prof, v) + .012 * math.exp(-((v - .47) / .03) ** 2), z + .05 * a ** 4))
    n = nv + 1; o = mesh("bumper", vs, [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(nu) for j in range(nv)], M["zinc"], smooth_angle=45)
    m = o.modifiers.new("s", "SOLIDIFY"); m.thickness = .012; bake(o)
    cuts = [prism(rounded([(-.36, .25), (.36, .25), (.3, .37), (-.3, .37)], .04), "y", -.2, .12), prism(rounded([(-.46, .06), (.46, .06), (.4, .16), (-.4, .16)], .035), "y", -.2, .14)] + [prism(rounded([(s * .58, .09), (s * .74, .11), (s * .72, .2), (s * .57, .19)], .03), "y", -.2, .3) for s in (-1, 1)]
    for c in cuts: boolean(o, c)
    drop(*cuts); r = [o]
    for k in range(4): r.append(tube([(-.45 + .012 * k, .025 + .012 * (k / 3), .075 + k * .024), (0, .012, .075 + k * .024), (.45 - .012 * k, .025 + .012 * (k / 3), .075 + k * .024)], .0045, M["plastic"]))
    for k in range(5): r.append(tube([(-.33, .012, .262 + k * .022), (0, .0, .262 + k * .022), (.33, .012, .262 + k * .022)], .0042, M["gloss"]))
    return r + [cyl(.032, .012, (s * .655, .118, .155), M["lampglass"], "y", 40) for s in (-1, 1)]

def bumper():
    z0 = .13; L, W, H = 1.36, .98, .5; s = .76; P = [Piece(timber_pallet(L, W, z0))]; b = bumperpart(); n = 6; pitch = .115; y0 = -.36; zb = z0 + .05
    rails = []
    for x in (-.28, .28): rails += edge_rail(W - .06, n, y0 + .015, pitch, x, z0, .1, .05)
    P.append(Piece(rails))
    for i in range(n):
        k = i / (n - 1); p = scaled(Piece(inst(b), move=(-.2 + .4 * k, -.42 * (1 - k) + .08, .16 + .34 * k), span=(.12 + .1 * k, .88 + .12 * k)), s, zb); p.home.y = y0 + i * pitch; P.append(p)
    P.append(Piece([box(.05, W - .1, .03, (x, 0, zb + .46 * s + .02), M["plastic"], .005) for x in (-.2, .2)], move=(0, .1, .62), span=(0, .8)))
    hide(b); return P + crate(L, W, H, z0, lid_up=.86)

# ───────────── metal skid with axles ─────────────
def skid():
    S = M["skidblue"]; L, W = 1.5, 1.24; z = .2; o = []
    for s in (-1, 1): o += [box(L, .045, .05, (0, s * W / 2, z), S, .005), box(.045, W, .05, (s * L / 2, 0, z), S, .005)]
    o += [box(.035, W, .04, (x, 0, z), S, .004) for x in (-.45, -.15, .15, .45)] + [tube([(x, -W / 2, z + .03), (x, W / 2, z + .03)], .008, M["steel"], smooth_path=False) for x in (-.6, -.3, 0, .3, .6)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            o += [box(.06, .06, .34, (sx * L / 2, sy * W / 2, z + .03), S, .005), lathe([(.0, 0), (.025, 0), (.03, .02), (.012, .05), (0, .05)], M["skidyellow2"] if "skidyellow2" in M else M["limesolid"], (sx * L / 2, sy * W / 2, z + .2), "z", 24), box(.1, .1, .014, (sx * L / 2, sy * W / 2, .013), S, .003)]
    for s in (-1, 1): o += [box(.2, .05, .09, (s * .34, -W / 2, z - .07), S, .004), box(.15, .052, .045, (s * .34, -W / 2, z - .07), M["plastic"], .002)]
    ys = (-.42, -.14, .14, .42); sup = []
    for y in ys:
        for x in (-.28, .28): sup += [prism([(y - .06, z + .02), (y + .06, z + .02), (y + .05, z + .13), (y + .03, z + .135), (y, z + .105), (y - .03, z + .135), (y - .05, z + .13)], "x", x - .012, x + .012, S), box(.03, .09, .012, (x, y, z + .128), M["rubber"], .003)]
    P = [Piece(o), Piece(sup)]; clamps = []
    for i, y in enumerate(ys):
        G = axle_core(y, z + .16); objs = [q for k in G for q in G[k]]; up = (.5, .34, .5, .34)[i]
        P.append(Piece(objs, move=((-.16 if i % 2 else .16), (y * .35), up), span=(.12 + .05 * i, .85 + .05 * i)))
        for x in (-.28, .28): clamps += [tube([(x, y - .045, z + .13), (x, y - .04, z + .2), (x, y, z + .215), (x, y + .04, z + .2), (x, y + .045, z + .13)], .0065, M["machined"]), cyl(.011, .03, (x, y, z + .225), M["skidyellow2"] if "skidyellow2" in M else M["limesolid"], "z", 6)]
    P.append(Piece(clamps, move=(0, 0, .86), span=(0, .8)))
    plate = [box(.34, .006, .075, (-.45, -W / 2 - .027, z + .0), M["white"], .002), brandlogo((-.59, -W / 2 - .031, z - .017), None, .28 / 5.2)]; P.append(Piece(plate)); return P

AUTO = dict(wheels=wheels, crank=crank, block=block, fender=fender, windshield=windshield, seat=seat, bumper=bumper, skid=skid)
