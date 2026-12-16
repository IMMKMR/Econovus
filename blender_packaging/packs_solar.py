"""Solar and consumer-goods packs.
  solar8  : 8-in-1 solar panel pack, from Econovus' Final Assembly Drawing (Vikas Powar / Pradhan sir):
            Junglewood pallet, separation plate, corrugated sleeve, sleeve holder (front) with 6 x dia 32 mm
            Rotolock holes, internal supports, top cap. Eight PV modules stand on edge inside.
  tv      : LED TV carton with paper end caps and top/bottom jaws (EPS-free)
  fridge  : refrigerator on a palletless paper base, edge protectors, top cap
  washer  : front-load washing machine, palletless base, honeycomb pad, corner posts
  ac      : split air conditioner, indoor and outdoor unit cartons
Used by families.py; renders to sequences/fam-<key>-light.
The products are our own illustrative models, not a customer's product."""
from families_kit import *


def extra():
    M["appliance"] = principled("appliance", hexc("#eef0f1"), .22, 0, Clearcoat=.8, Clearcoat_Roughness=.06)
    M["steelapp"] = cast("steelapp", "#c4c9cd", .28, 1, 900, .02, .04)
    M["screen"] = principled("screen", hexc("#05070b"), .04, 0, Clearcoat=1, Clearcoat_Roughness=.02, Specular=.9)
    M["glassdark"] = principled("glassdark", hexc("#1a242c"), .03, 0, Alpha=.55, Clearcoat=1, Specular=.9)
    M["greyapp"] = cast("greyapp", "#a9aeb1", .45, .15, 300, .05)
    M["darkgrey"] = cast("darkgrey", "#2b2f33", .5, .1, 300, .08)
    M["paperpulp"] = kraft("paperpulp", "#cfbd9a", "#b7a27c", 60, .3)
    M["jungle"] = timber("jungle", "#a9784b", "#7d5531")
    M["junglez"] = timber("junglez", "#a3744a", "#77502f", "y")
    # photovoltaic cells: brick texture gives the cell grid and the silver gaps between cells
    m = principled("cells", hexc("#0b1a3c"), .07, .25, Clearcoat=1, Clearcoat_Roughness=.03, Specular=.8)
    t = m.node_tree; n = t.nodes; l = t.links; b = n["Principled BSDF"]
    tc = n.new("ShaderNodeTexCoord"); sp = n.new("ShaderNodeSeparateXYZ"); cb = n.new("ShaderNodeCombineXYZ"); br = n.new("ShaderNodeTexBrick")
    br.offset = 0; br.offset_frequency = 1; br.squash = 1
    br.inputs["Color1"].default_value = (*hexc("#0c1d44"), 1); br.inputs["Color2"].default_value = (*hexc("#0a1838"), 1); br.inputs["Mortar"].default_value = (*hexc("#9aa7b4"), 1)
    br.inputs["Scale"].default_value = 1; br.inputs["Mortar Size"].default_value = .0035; br.inputs["Brick Width"].default_value = .1835; br.inputs["Row Height"].default_value = .1835
    l.new(tc.outputs["Object"], sp.inputs[0]); l.new(sp.outputs[0], cb.inputs[0]); l.new(sp.outputs[2], cb.inputs[1])
    l.new(cb.outputs[0], br.inputs["Vector"]); l.new(br.outputs["Color"], b.inputs["Base Color"])
    M["cells"] = m


def shift(P, d):
    d = Vector(d)
    for p in P: p.home = p.home + d; p.root.location = p.root.location + d
    return P


def jungle_pallet(L, W, h=.13):
    """Junglewood pallet: top deck boards, stringers, blocks and bottom runners"""
    o = []; n = max(6, int(L / .16))
    for i in range(n): o.append(box(L / n * .8, W, .02, (-L / 2 + L / n * (i + .5), 0, h - .01), M["junglez"], .003))
    for y in (-W / 2 + .045, W / 2 - .045): o.append(box(L, .09, .022, (0, y, h - .031), M["jungle"], .003))
    for x in [(-L / 2 + .06) + k * (L - .12) / 4 for k in range(5)]:
        for y in (-W / 2 + .045, W / 2 - .045): o.append(box(.1, .09, h - .064, (x, y, .022 + (h - .064) / 2), M["jungle"], .004))
    for y in (-W / 2 + .045, W / 2 - .045): o.append(box(L, .09, .022, (0, y, .011), M["jungle"], .003))
    return o


def pv_panel(x, y, z, L=2.278, H=1.134, T=.035):
    """framed PV module standing on its long edge, glass facing -y; (x, y, z) = centre of the bottom edge"""
    f = .035; o = []
    o.append(box(L, T, f, (x, y, z + f / 2), M["alu"], .002)); o.append(box(L, T, f, (x, y, z + H - f / 2), M["alu"], .002))
    for s in (-1, 1): o.append(box(f, T, H - 2 * f, (x + s * (L / 2 - f / 2), y, z + H / 2), M["alu"], .002))
    o.append(box(L - 2 * f + .004, .004, H - 2 * f + .004, (x, y - T / 2 + .006, z + H / 2), M["cells"], 0))
    o.append(box(L - 2 * f, .002, H - 2 * f, (x, y + T / 2 - .004, z + H / 2), M["white"], 0))           # back sheet
    o.append(box(.16, .02, .1, (x, y + T / 2 + .006, z + H * .82), M["plastic"], .004))               # junction box
    for s in (-1, 1): o.append(tube([(x + s * .06, y + T / 2 + .012, z + H * .78), (x + s * .3, y + T / 2 + .014, z + H * .7), (x + s * .45, y + T / 2 + .012, z + H * .76)], .0045, M["rubber"]))
    return o


# ───────────── 8-in-1 solar panel pack (Final Assembly Drawing) ─────────────
def solar8():
    PT, gap, N = .035, .006, 8; ph = .13
    L, W, H, t = 2.44, .40, 1.18, .012
    z0 = ph + .012; P = []
    P.append(Piece(jungle_pallet(L + .04, W + .1, ph)))
    P.append(Piece([slab(L + .02, W + .08, .012, (0, 0, ph + .006))]))                                  # separation plate
    zc = z0 + H / 2
    # sleeve: back and two ends (stay see-through at rest so the modules read)
    sleeve = [wall(L, t, H, (0, W / 2 - t / 2, zc), "rear")] + [wall(t, W - t, H, (s * (L / 2 - t / 2), t / 2, zc), "rear") for s in (-1, 1)]
    post = lambda x, y: slab(.05, .045, H - .01, (x, y, zc), M["edge"])
    xi = L / 2 - t - .03; sleeve += [post(s * xi, W / 2 - t - .026) for s in (-1, 1)] + [post(s * L * .17, W / 2 - t - .026) for s in (-1, 1)]
    P.append(Piece(sleeve, move=(0, .5, 1.25), span=(.16, .72)))
    # sleeve holder: the front panel, fixed with Rotolock through 6 x dia 32 mm holes
    fr = [wall(L, t, H, (0, -W / 2 + t / 2, zc), "front")] + [post(s * xi, -W / 2 + t + .026) for s in (-1, 1)] + [post(s * L * .17, -W / 2 + t + .026) for s in (-1, 1)]
    for s in (-1, 1):
        for k in (.18, .5, .82):
            fr.append(cyl(.016, .006, (s * (L / 2 - .05), -W / 2 - .002, z0 + H * k), M["ink"], "y", 24))
            fr.append(cyl(.022, .004, (s * (L / 2 - .05), -W / 2 - .006, z0 + H * k), M["machined"], "y", 24))
    hb = .15; lw = min(L * .45, hb * .6 / .1213)
    fr.append(slab(L, .004, hb, (0, -W / 2 - .0005, z0 + hb / 2))); fr.append(brandlogo((-L / 2 + .08, -W / 2 - .003, z0 + (hb - lw * .1213) / 2), None, lw / 5.2))
    fr += marks(L / 2 - .32, z0 + H * .72, -W / 2) + label(L / 2 - .3, z0 + H * .42, -W / 2, .17)
    P.append(Piece(fr, fold=((0, -W / 2, z0), "x", 1), move=(0, -.05, -z0 + t), span=(.08, .6)))
    # top cap
    cap = [slab(L + .03, W + .03, .022, (0, 0, z0 + H + .011))] + [slab(L + .03, .012, .09, (0, s * (W / 2 + .009), z0 + H - .045 + .001)) for s in (-1, 1)] + [slab(.012, W + .006, .09, (s * (L / 2 + .009), 0, z0 + H - .045 + .001)) for s in (-1, 1)]
    cap.append(toplogo_flat(0, -W * .1, z0 + H + .0225, .5))
    P.append(Piece(cap, move=(0, .5, 1.85), span=(0, .62)))
    # straps
    st = []
    for x in (-.8, 0, .8): st += strap(x, .03, z0 + H + .022 - .03, W + .04, M["green"])
    P.append(Piece(st, move=(0, 0, 7.5), span=(0, .34), noframe=True))
    # eight modules, on edge, front one first out
    y0 = -(N * PT + (N - 1) * gap) / 2 + PT / 2
    for i in range(N):
        y = y0 + i * (PT + gap)                                             # i = 0 is the front module: it travels furthest and first
        P.append(Piece(pv_panel(0, y, z0 + .006), move=(0, -(.3 + .2 * (N - 1 - i)), 0), span=(.36 + .035 * i, .86 + .012 * i)))
    return P


def toplogo_flat(x, y, z, w):
    o = brandlogo((0, 0, 0), None, w / 5.2); o.rotation_euler = (rad(-90), 0, 0); o.location = (x - w / 2, y - w * .0607, z); return o


# ───────────── LED TV ─────────────
def tv_set(x, y, z, Wd=1.46, Ht=.85):
    o = [box(Wd, .012, Ht, (x, y - .006, z + Ht / 2), M["gloss"], .004), box(Wd - .02, .002, Ht - .02, (x, y - .0125, z + Ht / 2 + .002), M["screen"], 0)]
    o.append(box(Wd * .9, .05, Ht * .78, (x, y + .03, z + Ht * .5), M["plastic"], .02))
    o.append(box(.12, .004, .018, (x, y - .013, z + .012), M["darkgrey"], .002))
    return o


def tv():
    Wd, Ht = 1.46, .85; L, W, H = 1.64, .22, 1.02; z0 = .012; P = [Piece([slab(L, W, .012, (0, 0, .006))])]
    P += crate(L, W, H, z0, lid_up=.55)
    P.append(Piece(tv_set(0, -.01, z0 + .085, Wd, Ht)))
    jw = (W - .03 - .09) / 2
    for s in (-1, 1):                                                       # moulded-paper end caps with a slot for the TV edge
        cap = [slab(.035, W - .03, H - .03, (s * (L / 2 - .035), 0, z0 + H / 2), M["paperpulp"])]
        cap += [slab(.08, jw, H - .1, (s * (L / 2 - .09), sy * (W / 2 - .015 - jw / 2), z0 + H / 2), M["paperpulp"]) for sy in (-1, 1)]
        P.append(Piece(cap, move=(s * .42, 0, .0), span=(.25, .8)))
    for zz, mv in ((z0 + .045, -.0), (z0 + H - .05, .38)):                  # top and bottom jaws
        q = [slab(L - .26, jw, .07, (0, sy * (W / 2 - .015 - jw / 2), zz), M["paperpulp"]) for sy in (-1, 1)]
        P.append(Piece(q, move=(0, -.0, mv) if mv else (0, -.32, 0), span=(.3, .85)))
    P.append(Piece([slab(.3, .12, .06, (L / 2 - .32, .0, z0 + .03 + .07))], move=(.1, -.35, 0), span=(.35, .9)))   # accessory box
    return P


# ───────────── refrigerator ─────────────
def fridge_unit(z, w=.7, d=.68, h=1.78):
    S = M["steelapp"]; o = [box(w, d, h, (0, .01, z + h / 2), S, .012)]
    hf = h * .3; g = .006
    o.append(box(w - .006, .045, hf - g, (0, -d / 2 - .012, z + h - hf / 2), S, .01))
    o.append(box(w - .006, .045, h - hf - g - .04, (0, -d / 2 - .012, z + .04 + (h - hf - .04) / 2), S, .01))
    o.append(box(w - .02, .02, .04, (0, -d / 2 + .005, z + .02), M["darkgrey"], .004))
    for zz, hh in ((z + h - hf * .62, hf * .5), (z + .04 + (h - hf) * .55, (h - hf) * .42)):
        o.append(cyl(.012, hh, (w / 2 - .06, -d / 2 - .06, zz), M["chrome"], "z", 20, None, .002))
        for k in (-1, 1): o.append(cyl(.008, .03, (w / 2 - .06, -d / 2 - .045, zz + k * hh * .45), M["chrome"], "y", 16))
    o.append(box(.11, .003, .06, (-w / 2 + .14, -d / 2 - .036, z + h - hf - .12), M["screen"], .002))
    return o


def corner_guard(x, y, z0, h, sx, sy, a=.07, t=.008):
    return [slab(a, t, h, (x - sx * a / 2, y, z0 + h / 2), M["board"]), slab(t, a, h, (x, y - sy * a / 2, z0 + h / 2), M["board"])]


def fridge():
    w, d, h = .7, .68, 1.78; L, W, H = .8, .78, 1.9; fh = .1; z0 = fh; P = [Piece(paper_feet(L, W, fh))]
    P += crate(L, W, H, z0, lid_up=1.05)
    P.append(Piece([slab(L - .03, W - .03, .04, (0, 0, z0 + .02), M["paperpulp"])]))
    P.append(Piece(fridge_unit(z0 + .04, w, d, h)))
    P.append(Piece([slab(w + .04, d + .06, .06, (0, 0, z0 + .04 + h + .03), M["paperpulp"])], move=(0, 0, .6), span=(.18, .78)))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P.append(Piece(corner_guard(sx * (w / 2 + .012), sy * (d / 2 + .02), z0 + .06, h - .06, -sx, -sy), move=(sx * .26, sy * .26, 0), span=(.25, .85)))
    return P


# ───────────── washing machine ─────────────
def washer_unit(z, w=.6, d=.58, h=.85):
    A = M["appliance"]; o = [box(w, d, h, (0, 0, z + h / 2), A, .015)]
    o.append(box(w - .01, .006, .13, (0, -d / 2 - .002, z + h - .075), M["greyapp"], .003))
    o.append(box(.14, .004, .045, (-w / 2 + .12, -d / 2 - .006, z + h - .07), M["appliance"], .003))
    o.append(box(.12, .003, .05, (.06, -d / 2 - .006, z + h - .075), M["screen"], .002))
    o.append(cyl(.032, .03, (w / 2 - .1, -d / 2 - .015, z + h - .075), M["chrome"], "y", 32, None, .004))
    cz = z + h * .46; Y = -d / 2 - .045
    o.append(lathe([(.16, 0), (.215, 0), (.222, .012), (.218, .03), (.16, .045), (.16, 0)], M["chrome"], (0, Y, cz), "y", 96))
    o.append(lathe([(0, .012), (.162, .012), (.162, .03), (0, .04)], M["glassdark"], (0, Y, cz), "y", 64))
    o.append(box(w - .04, .004, .05, (0, -d / 2 - .002, z + .03), M["greyapp"], .002))
    return o


def washer():
    w, d, h = .6, .58, .85; L, W, H = .7, .68, .98; fh = .1; z0 = fh; P = [Piece(paper_feet(L, W, fh))]
    P += crate(L, W, H, z0, lid_up=.8)
    P.append(Piece([slab(L - .03, W - .03, .035, (0, 0, z0 + .0175), M["paperpulp"])]))
    P.append(Piece(washer_unit(z0 + .035, w, d, h)))
    pad = [slab(w + .04, d + .04, .05, (0, 0, z0 + .035 + h + .025), M["paperpulp"])]
    for i in range(7): pad.append(box(w + .02, .006, .046, (0, -d / 2 + .02 + i * (d - .04) / 6, z0 + .035 + h + .025), M["board"], 0))
    P.append(Piece(pad, move=(0, 0, .45), span=(.18, .78)))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P.append(Piece(corner_guard(sx * (w / 2 + .012), sy * (d / 2 + .012), z0 + .04, h - .02, -sx, -sy), move=(sx * .22, sy * .22, 0), span=(.25, .85)))
    return P


# ───────────── split air conditioner ─────────────
def ac_indoor(x, y, z, w=.95, d=.22, h=.3):
    A = M["appliance"]; o = [box(w, d, h, (x, y, z + h / 2), A, .04)]
    o.append(box(w - .06, .01, .05, (x, y - d / 2 + .01, z + .05), M["darkgrey"], .006))
    for i in range(4): o.append(box(w - .08, .004, .006, (x, y - d / 2 + .006, z + .03 + i * .012), M["greyapp"], 0))
    o.append(box(.06, .003, .018, (x + w / 2 - .12, y - d / 2 - .001, z + h * .55), M["screen"], .002))
    return o


def ac_outdoor(x, y, z, w=.8, d=.3, h=.55):
    G = M["appliance"]; o = [box(w, d, h, (x, y, z + h / 2), G, .012)]
    fx = x - w * .15; fz = z + h / 2; Y = y - d / 2 - .012
    o.append(lathe([(.2, 0), (.215, 0), (.215, .012), (.2, .012), (.2, 0)], M["darkgrey"], (fx, Y, fz), "y", 72))
    for r in (.05, .09, .13, .17): o.append(lathe([(r, .002), (r + .004, .002), (r + .004, .006), (r, .006), (r, .002)], M["darkgrey"], (fx, Y, fz), "y", 64))
    o.append(lathe([(0, .02), (.2, .02), (.2, .024), (0, .024)], M["plastic"], (fx, Y, fz), "y", 64))
    o.append(box(.006, .004, .4, (fx, Y + .003, fz), M["darkgrey"], 0)); o.append(box(.4, .004, .006, (fx, Y + .003, fz), M["darkgrey"], 0))
    o.append(box(.18, .01, h - .1, (x + w / 2 - .12, y - d / 2 - .002, z + h / 2), M["greyapp"], .004))
    return o


def ac():
    P = []
    L1, W1, H1 = 1.06, .32, .42; z1 = .012                                  # indoor unit carton
    a = [Piece([slab(L1, W1, .012, (0, 0, .006))])] + crate(L1, W1, H1, z1, lid_up=.45)
    a.append(Piece(ac_indoor(0, 0, z1 + .05)))
    for s in (-1, 1): a.append(Piece([slab(.05, W1 - .03, H1 - .03, (s * (L1 / 2 - .045), 0, z1 + H1 / 2), M["paperpulp"])], move=(s * .28, 0, 0), span=(.25, .8)))
    P += shift(a, (-.6, .05, 0))
    L2, W2, H2 = .92, .42, .68; fh = .1; z2 = fh                            # outdoor unit carton on a palletless base
    b = [Piece(paper_feet(L2, W2, fh))] + crate(L2, W2, H2, z2, lid_up=.6)
    b.append(Piece(ac_outdoor(0, 0, z2 + .05)))
    b.append(Piece([slab(L2 - .03, W2 - .03, .05, (0, 0, z2 + .025), M["paperpulp"])]))
    b.append(Piece([slab(.86, .36, .05, (0, 0, z2 + .05 + .55 + .025), M["paperpulp"])], move=(0, 0, .35), span=(.2, .8)))
    P += shift(b, (.55, -.05, 0))
    return P


SOLAR = dict(solar8=solar8, tv=tv, fridge=fridge, washer=washer, ac=ac)
