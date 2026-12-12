"""Expendable and consumer packs (econovus.co.in/expendable-packaging-solution and design-engineering-solution).
Used by families.py: fefco imc beverage sleeve creative ecom food"""
from families_kit import *
import families_kit

def extra():
    M["tape"] = principled("tape", hexc("#b98f5c"), .22, 0, Clearcoat=.5)
    M["card"] = cast("card", "#f3f3ee", .55, 0, 500, .04, .05); M["cardin"] = cast("cardin", "#d9c7a6", .8, 0, 300, .08)
    M["printgreen"] = principled("printgreen", hexc("#1b7a3c"), .4, 0, Clearcoat=.3); M["printlime"] = principled("printlime", hexc("#a4bb12"), .4, 0, Clearcoat=.3); M["printpine"] = principled("printpine", hexc("#0c3b2a"), .42, 0, Clearcoat=.3)
    M["bottle"] = principled("bottle", hexc("#2c5a1c"), .06, 0, Alpha=.8, Clearcoat=1, Specular=.9); M["cream"] = principled("cream", hexc("#f4f1e6"), .22, 0, Clearcoat=.6)
    M["tissue"] = principled("tissue", hexc("#dfe8cf"), .9); M["bun"] = cast("bun", "#c98a45", .5, 0, 60, .12); M["leaf"] = principled("leaf", hexc("#5d9a2c"), .55); M["tomato"] = principled("tomato", hexc("#c23a22"), .35); M["patty"] = cast("patty", "#4a2c1a", .8, 0, 90, .6); M["cheese"] = principled("cheese", hexc("#eab530"), .4)

class Hinge(Piece):
    """turns about a hinge line: point, axis ('x' or 'y'), closed angle -> open angle in degrees"""
    def __init__(self, objs, at, axis, a0, a1, span=(0, 1), move=(0, 0, 0)):
        super().__init__(objs, move=move, span=span); self.home = Vector(at); self.ax, self.a0, self.a1 = axis, a0, a1
        for o in self.objs: o.location = Vector(o.location) - self.home
        self.set(0)
    def set(self, f):
        a, b = self.span; k = smooth((f - a) / (b - a)); v = rad(self.a0 + (self.a1 - self.a0) * k)
        self.root.location = self.home + self.move * k; self.root.rotation_euler = (v, 0, 0) if self.ax == "x" else (0, v, 0)

def wraplogo(x, y, z, R, w, mat=None, facing=-32):
    """logo wrapped round a bottle or cup, turned towards the camera; z is the bottom of the letters"""
    o = brandlogo((0, 0, 0), None, w / 5.2, mat); me = o.data.copy(); o.data = me
    for v in me.vertices: a = rad(facing) + (v.co.x - .5) * w / R; zz = v.co.z * w; v.co = (R * math.sin(a), -R * math.cos(a), zz)
    o.scale = (1, 1, 1); o.location = (x, y, z); me.update(); return o

def wb(sx, sy, sz, loc, mat): return box(sx, sy, sz, loc, mat, .0015)

def toplogo(x, y, z, w, mat=None):
    o = brandlogo((0, 0, 0), None, w / 5.2, mat); o.rotation_euler = (rad(-90), 0, 0); o.location = (x - w / 2, y - w * .0607, z); return o

def rsc(cx, cy, L, W, H, t=.006, z=0, mat=None, openness=-118, span=(0, .7), lift=None):
    """regular slotted carton (FEFCO 0201) with four opening flaps. Returns (body piece, flaps)"""
    m = mat or M["board"]; b = [slab(L, W, t, (cx, cy, z + t / 2), m)]
    for s in (-1, 1): b += [slab(L, t, H, (cx, cy + s * (W / 2 - t / 2), z + H / 2), m), slab(t, W - 2 * t, H, (cx + s * (L / 2 - t / 2), cy, z + H / 2), m)]
    F = []
    for s in (-1, 1):                                           # short flaps under, long flaps over
        F.append(Hinge([slab(W / 2 - .004, W - .012, t, (cx + s * (L / 2 - W / 4), cy, z + H - t / 2), m)], (cx + s * (L / 2), cy, z + H - t / 2), "y", 0, s * -openness * -1 * -1, (span[0] + .12, span[1] + .12)))
        F.append(Hinge([slab(L, W / 2 - .002, t, (cx, cy + s * (W / 4), z + H + t / 2 + .001), m)] + ([box(L + .001, .023, .0012, (cx, cy + s * .0115, z + H + t + .0016), M["tape"], 0)]), (cx, cy + s * (W / 2), z + H + t / 2), "x", 0, s * openness, span))
    return b, F

def fefco():
    P = []; L, W, H = .52, .38, .34                                # 0201, opening
    b, F = rsc(-.1, .12, L, W, H); f = .12 - W / 2
    b += marks(.06, H * .68, f, .75) + label(.08, H * .27, f, .1) + [brandlogo((-.33, f - .0008, H * .42), None, .2 / 5.2)]; P += [Piece(b)] + F
    P += [Piece([wb(.22, .15, .16, (-.1 + s * .12, .12, .1), M["card"]), wb(.222, .03, .162, (-.1 + s * .12, .12, .1), M["printgreen"])], move=(s * .04, 0, .4), span=(.3, 1)) for s in (-1, 1)]
    x, y = .36, -.2; l, w, h, t = .3, .24, .13, .005                # 0300 telescope box
    P.append(Piece([slab(l, w, t, (x, y, t / 2))] + [slab(l, t, h, (x, y + s * w / 2, h / 2)) for s in (-1, 1)] + [slab(t, w, h, (x + s * l / 2, y, h / 2)) for s in (-1, 1)]))
    lid = [slab(l + .02, w + .02, t, (x, y, h + .008))] + [slab(l + .02, t, h * .8, (x, y + s * (w / 2 + .01), h * .6 + .006)) for s in (-1, 1)] + [slab(t, w + .02, h * .8, (x + s * (l / 2 + .01), y, h * .6 + .006)) for s in (-1, 1)]
    P.append(Piece(lid + [toplogo(x, y, h + .0112, .2)], move=(.0, .03, .26), span=(.1, .8)))
    P.append(Piece([lathe([(0, 0), (.04, 0), (.044, .01), (.044, .07), (.03, .085), (0, .085)], M["machined"], (x + a * .08, y + c * .06, .012), "z", 48) for a in (-1, 0, 1) for c in (-1, 1)], move=(0, 0, .05), span=(.3, 1)))
    x, y = -.44, -.3; l, w, h = .28, .2, .09                        # 0427 mailer
    P.append(Piece([slab(l, w, t, (x, y, t / 2)), slab(l, t, h, (x, y + w / 2, h / 2)), slab(l, t, h, (x, y - w / 2, h / 2))] + [slab(t, w, h, (x + s * l / 2, y, h / 2)) for s in (-1, 1)] + [slab(l * .86, w * .8, .03, (x, y, .03), M["tissue"])]))
    P.append(Hinge([slab(l, w, t, (x, y, h + t / 2)), slab(l - .02, t, h * .7, (x, y - w / 2 + .006, h * .62)), toplogo(x, y, h + t + .0004, .19)], (x, y + w / 2, h), "x", 0, -112, (.05, .75)))
    return P

def imc():
    L, W, H = .74, .56, .46; b, F = rsc(0, 0, L, W, H, .009); f = -W / 2
    b += marks(L / 2 - .16, H * .72, f, .9) + label(L / 2 - .13, H * .3, f, .13) + [brandlogo((-L / 2 + .06, f - .0008, H * .4), None, .32 / 5.2)]; P = [Piece(b)] + F
    l, w, h = .225, .255, .2
    for k in range(2):
        for i in range(3):
            for j in range(2):
                x, y, z = (i - 1) * (l + .008), (j - .5) * (w + .008), .012 + k * (h + .006); q = [slab(l, w, h, (x, y, z + h / 2), M["board"]), box(l + .001, .03, .001, (x, y, z + h + .0005), M["tape"], 0), brandlogo((x - .075, y - w / 2 - .0008, z + .1), None, .15 / 5.2), toplogo(x, y + .06, z + h + .0012, .14)] + label(x + .05, z + .05, y - w / 2, .07)
                P.append(Piece(q, move=((i - 1) * .07, (j - .5) * .08, .5 + k * .3), span=(.34 - .08 * k, 1)))
    return P

def bottle(x, y, z=0, s=1.0, glass="bottle", lab=True):
    pr = [(0, .004), (.02, 0), (.028, .003), (.0305, .01), (.0305, .13), (.029, .15), (.019, .178), (.0135, .2), (.0125, .238), (.0145, .24), (.0145, .247), (.0125, .249), (.0125, .252), (0, .252)]
    o = [lathe([(r * s, h * s) for r, h in pr], M[glass], (x, y, z), "z", 72, 40), lathe([(.0148 * s, .243 * s), (.0155 * s, .244 * s), (.0155 * s, .256 * s), (.013 * s, .26 * s), (0, .2605 * s)], M["printlime"], (x, y, z), "z", 48)]
    if lab:
        o += [lathe([(.0309 * s, .045 * s), (.0309 * s, .112 * s)], M["cream"], (x, y, z), "z", 72), lathe([(.0311 * s, .05 * s), (.0311 * s, .056 * s)], M["printgreen"], (x, y, z), "z", 72), lathe([(.0311 * s, .101 * s), (.0311 * s, .107 * s)], M["printgreen"], (x, y, z), "z", 72)]
        o.append(wraplogo(x, y, z + .074 * s, .0313 * s, .05 * s))
    return o

def beverage():
    t = .005; px, py = .074, .078; L, W = px * 3 + .02, py * 2 + .03; b = [slab(L, W, t, (0, 0, t / 2))]
    for s in (-1, 1): b += [slab(L, t, .13, (0, s * W / 2, .065)), slab(t, W, .05, (s * L / 2, 0, .025))]
    end = rounded([(-W / 2, .0), (W / 2, .0), (W / 2, .14), (.035, .285), (-.035, .285), (-W / 2, .14)], .012)
    for s in (-1, 1): b.append(prism(end, "x", s * L / 2 - t / 2, s * L / 2 + t / 2, M["board"]))
    h = prism(rounded([(-L / 2, .0), (L / 2, .0), (L / 2, .33), (L / 2 - .03, .36), (-L / 2 + .03, .36), (-L / 2, .33)], .02), "y", -t, t, M["board"]); c = prism(rounded([(-.055, .305), (.055, .305), (.055, .338), (-.055, .338)], .016), "y", -.1, .1); boolean(h, c); drop(c); b.append(h)
    b += [slab(t, W - .01, .12, (x, 0, .065)) for x in (-px / 2, px / 2)]
    b += [brandlogo((-.085, -W / 2 - t / 2 - .0008, .062), None, .17 / 5.2), box(L, .0012, .012, (0, -W / 2 - t / 2 - .0006, .02), M["printgreen"], 0)]; P = [Piece(b)]
    for i in range(3):
        for j in range(2): P.append(Piece(bottle((i - 1) * px, (j - .5) * py, t), move=((i - 1) * .035, (j - .5) * .1, .2 + .035 * ((i * 2 + j) % 3)), span=(.05 + .05 * (i + j), .8 + .04 * (i + j))))
    return P

def sleeve():
    """flexo-printed hanging sleeve round a bottle, with its flat blank beside it"""
    w, h, t = .096, .225, .0026; P = []; G = M["card"]; s0 = 1.0
    back = prism(rounded([(-w / 2, 0), (w / 2, 0), (w / 2, h), (.026, .33), (-.026, .33), (-w / 2, h)], .008), "y", w / 2 - t, w / 2, G); c = prism(rounded([(-.014, .292), (.014, .292), (.014, .315), (-.014, .315)], .01), "y", 0, .2); boolean(back, c); drop(c)
    b = [back, slab(w, w, t, (0, 0, t / 2), G), prism([(-w / 2 + .002, .03), (w / 2 - .002, .03), (w / 2 - .002, .06), (-w / 2 + .002, .05)], "y", w / 2 + .0002, w / 2 + .0008, M["printgreen"])]; P.append(Piece(b))
    side = lambda s: [slab(t, w, h, (s * w / 2, 0, h / 2), G), prism([(-w / 2, 0), (w / 2, 0), (w / 2, .09), (-w / 2, .05)], "x", s * (w / 2 + t / 2 + .0002), s * (w / 2 + t / 2 + .0008), M["printgreen"]), prism([(-w / 2, .055), (w / 2, .095), (w / 2, .104), (-w / 2, .064)], "x", s * (w / 2 + t / 2 + .0002), s * (w / 2 + t / 2 + .0008), M["printlime"])]
    for s in (-1, 1): P.append(Hinge(side(s), (s * w / 2, 0, t), "y", 0, s * 96, (.18, .9)))
    fr = slab(w, t, h, (0, -w / 2, h / 2), G); c = prism(rounded([(-.026, .115), (.026, .115), (.02, .2), (-.02, .2)], .018), "y", -.2, 0); boolean(fr, c); drop(c)
    fr.data.materials.clear(); fr.data.materials.append(G)
    P.append(Hinge([fr, prism([(-w / 2, 0), (w / 2, 0), (w / 2, .05), (-w / 2, .09)], "y", -w / 2 - t / 2 - .0008, -w / 2 - t / 2 - .0002, M["printgreen"]), prism([(-w / 2, .095), (w / 2, .055), (w / 2, .064), (-w / 2, .104)], "y", -w / 2 - t / 2 - .0008, -w / 2 - t / 2 - .0002, M["printlime"]), brandlogo((-.038, -w / 2 - t / 2 - .0012, .028), M["white"], .076 / 5.2, M["white"])], (0, -w / 2, t), "x", 0, 96, (.05, .75)))
    P.append(Piece(bottle(0, 0, t, 1.0), move=(0, 0, .05), span=(.2, 1)))
    P.append(Piece(bottle(-.2, .09, 0, 1.0, "bottle") + bottle(.2, .12, 0, 1.0, "bottle"))); return P

def creative():
    L, W, H, t = .15, .075, .27, .003; C = M["card"]; G, LM = M["printgreen"], M["printlime"]; f = -W / 2
    wave = lambda a, b, z0, d: [( -L / 2 + L * i / 24, z0 + d * math.sin(i / 24 * math.pi * 1.5 + a)) for i in range(25)] + [(L / 2 - L * i / 24, z0 + b + d * math.sin((24 - i) / 24 * math.pi * 1.5 + a)) for i in range(25)]
    b = [slab(L, W, t, (0, 0, t / 2), C), slab(L, t, H, (0, W / 2, H / 2), C), slab(L, t, H, (0, f, H / 2), C)] + [slab(t, W, H, (s * L / 2, 0, H / 2), C) for s in (-1, 1)]
    b += [prism(wave(0, .05, .05, .02), "y", f - t / 2 - .0008, f - t / 2 - .0002, G), prism(wave(.35, .012, .115, .02), "y", f - t / 2 - .0009, f - t / 2 - .0003, LM), slab(t * .2, W, .07, (-L / 2 - t / 2 - .0003, 0, .075), G), slab(t * .2, W, .012, (-L / 2 - t / 2 - .0004, 0, .125), LM), brandlogo((-.055, f - t / 2 - .0012, .2), None, .11 / 5.2), box(.05, .0008, .003, (-.03, f - t / 2 - .0006, .182), M["printpine"], 0), box(.075, .0008, .003, (-.0175, f - t / 2 - .0006, .172), M["printpine"], 0)]
    P = [Piece(b)]; P.append(Hinge([slab(L, W, t, (0, 0, H + t / 2), C), slab(L - .006, t * .8, .03, (0, f + .004, H - .014), C)], (0, W / 2, H), "x", 0, -125, (0, .55)))
    for s in (-1, 1): P.append(Hinge([slab(.05, W - .006, t * .7, (s * (L / 2 - .025), 0, H - .002), C)], (s * L / 2, 0, H - .002), "y", 0, s * 118, (.12, .65)))
    P.append(Piece([lathe([(0, 0), (.03, 0), (.033, .005), (.033, .15), (.029, .162), (.014, .17), (.014, .178), (0, .178)], M["cream"], (0, 0, .006), "z", 80), lathe([(0, .178), (.019, .178), (.02, .181), (.02, .214), (.018, .218), (0, .218)], M["printpine"], (0, 0, .006), "z", 64), lathe([(.0332, .03), (.0332, .055)], G, (0, 0, .006), "z", 80), lathe([(.0333, .058), (.0333, .063)], LM, (0, 0, .006), "z", 80), wraplogo(0, 0, .105, .0334, .054)], move=(0, 0, .25), span=(.25, 1)))
    x, y = .16, -.04; z = .0015                                     # the flat die-cut blank of the same carton
    die = [(0, 0), (L, 0), (L, .05), (L + W, .05), (L + W, 0), (2 * L + W, 0)]; poly = [(0, .05), (.005, 0), (L - .005, 0), (L, .05), (L, .05), (L + W, .05), (L + W, .05), (2 * L + W, .05), (2 * L + W, .05 + H * .6), (2 * L + W, .05 + H), (L + W, .05 + H), (L + W - .01, .05 + H + .05), (L + .01, .05 + H + .05), (L, .05 + H), (L - .004, .05 + H + W), (.004, .05 + H + W), (0, .05 + H), (-.02, .05 + H - .012), (-.02, .062)]
    q = [prism([(x + a * .8, y - .16 + b_ * .8) for a, b_ in poly], "z", 0, .0016, C)]; fold = lambda a, b_, c, d: box(abs(c - a) * .8 + .0008, abs(d - b_) * .8 + .0008, .0004, (x + (a + c) / 2 * .8, y - .16 + (b_ + d) / 2 * .8, .0019), M["label2"] if "label2" in M else M["printlime"], 0)
    q += [fold(0, .05, 2 * L + W, .05), fold(0, .05 + H, 2 * L + W, .05 + H), fold(L, .05, L, .05 + H), fold(L + W, .05, L + W, .05 + H)]
    for px0 in (0, L + W): q += [box(L * .8, .05 * .8, .0004, (x + (px0 + L / 2) * .8, y - .16 + .13 * .8, .002), G, 0), box(L * .8, .01 * .8, .0004, (x + (px0 + L / 2) * .8, y - .16 + .168 * .8, .002), LM, 0), toplogo(x + (px0 + L / 2) * .8, y - .16 + .27 * .8, .0024, .085)]
    P.append(Piece(q)); return P

def ecom():
    L, W, H, t = .46, .33, .12, .005; b = [slab(L, W, t, (0, 0, t / 2))] + [slab(L, t, H, (0, s * W / 2, H / 2)) for s in (-1, 1)] + [slab(t * 2, W, H, (s * L / 2, 0, H / 2)) for s in (-1, 1)]
    b += [brandlogo((-.13, -W / 2 - t / 2 - .0008, H * .42), None, .26 / 5.2)]; P = [Piece(b)]
    lid = [slab(L, W, t, (0, 0, H + t / 2)), slab(L - .025, t, H * .72, (0, -W / 2 + .01, H * .62)), toplogo(0, 0, H + t + .0006, .34), toplogo(0, 0, H + t + .0006, .34)] + [slab(t, W * .8, H * .5, (s * (L / 2 - .018), 0, H * .72)) for s in (-1, 1)]
    P.append(Hinge(lid, (0, W / 2, H), "x", 0, -112, (0, .62)))
    random.seed(7); sh = []                                          # shredded paper
    for i in range(90):
        x, y = random.uniform(-.17, .17), random.uniform(-.105, .105); a = random.uniform(0, 6.3); pts = [(x + .012 * k * math.cos(a + .5 * math.sin(k)), y + .012 * k * math.sin(a + .5 * math.sin(k)), .02 + random.uniform(0, .022) + .007 * math.sin(k * 1.7)) for k in range(5)]
        sh.append(tube(pts, 0, M["cardin"], flat=(.0018, .0003), res=3))
    P.append(Piece(sh, move=(0, 0, .03), span=(.25, 1)))
    P.append(Piece([wb(.15, .1, .05, (-.11, .055, .065), M["card"]), wb(.151, .03, .0508, (-.11, .055, .065), M["printgreen"]), toplogo(-.11, .085, .0906, .1)], move=(-.04, 0, .2), span=(.2, .95)))
    P.append(Piece([lathe([(0, 0), (.042, 0), (.045, .006), (.045, .052), (0, .052)], M["cream"], (.085, .055, .035), "z", 80), lathe([(0, .052), (.046, .052), (.047, .056), (.047, .07), (.044, .074), (0, .074)], M["printpine"], (.085, .055, .035), "z", 80), toplogo(.085, .055, .1096, .07, M["white"])], move=(0, 0, .27), span=(.26, 1)))
    P.append(Piece([wb(.3, .075, .036, (.0, -.075, .06), M["printlime"]), toplogo(0, -.075, .0786, .2, M["white"])], move=(.03, -.02, .15), span=(.3, 1)))
    return P

def food():
    P = []; t = .003; K = M["board"]                                  # burger box
    def tray(x, y, z, a, b, h, flip=False):
        vs = []; lo, hi = (b, a) if flip else (a, b)
        for s_, zz in ((lo, 0), (hi, h)):
            vs += [(x - s_, y - s_, z + zz), (x + s_, y - s_, z + zz), (x + s_, y + s_, z + zz), (x - s_, y + s_, z + zz)]
        fs = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)] + ([(4, 5, 6, 7)] if flip else [(0, 3, 2, 1)])
        o = mesh("tray", vs, fs, K, smooth_angle=10); m = o.modifiers.new("s", "SOLIDIFY"); m.thickness = .003; m.offset = 0; b_ = o.modifiers.new("b", "BEVEL"); b_.width = .0015; b_.segments = 2; return o
    x, y = -.02, -.06; P.append(Piece([tray(x, y, 0, .068, .085, .05), brandlogo((x - .045, y - .0805, .02), None, .09 / 5.2)]))
    P.append(Hinge([tray(x, y, .051, .068, .085, .05, True), toplogo(x, y, .1032, .1)], (x, y + .086, .051), "x", 0, -118, (0, .65)))
    P.append(Piece([lathe([(0, 0), (.05, 0), (.056, .006), (.055, .014), (0, .014)], M["bun"], (x, y, .008), "z", 64), lathe([(0, 0), (.055, 0), (.058, .006), (.055, .013), (0, .013)], M["patty"], (x, y, .024), "z", 64), box(.098, .098, .003, (x, y, .039), M["cheese"], .001, (0, 0, .5)), lathe([(0, 0), (.05, 0), (.05, .005), (0, .005)], M["tomato"], (x, y, .041), "z", 48), lathe([(.04 + .02 * .5, .0), (.062, .003), (.06, .006), (0, .005)], M["leaf"], (x, y, .046), "z", 22, 5), lathe([(0, 0), (.054, 0), (.0575, .008), (.052, .024), (.036, .036), (.016, .0415), (0, .042)], M["bun"], (x, y, .052), "z", 72, 60)], move=(0, 0, .07), span=(.25, 1)))
    cx, cy = .19, .03; C = M["card"]                                  # hot cup
    P.append(Piece([lathe([(0, .004), (.03, .004), (.031, 0), (.033, 0), (.0445, .125), (.046, .128), (.0445, .131), (.043, .128), (.032, .006)], C, (cx, cy, 0), "z", 96), lathe([(.0365, .035), (.0425, .098)], K, (cx, cy, 0), "z", 96), wraplogo(cx, cy, .062, .0408, .064)]))
    P.append(Piece([lathe([(.047, 0), (.048, .004), (.046, .012), (.042, .014), (.041, .008), (0, .008)], M["printpine"], (cx, cy, .126), "z", 96), box(.012, .004, .001, (cx, cy - .03, .1345), M["plastic"], .001)], move=(.02, 0, .12), span=(.1, .85)))
    bx, by, bw, bd, bh = -.02, .16, .19, .1, .27                       # paper bag
    bag = [slab(bw, .0025, bh, (bx, by + s * bd / 2, bh / 2), K) for s in (-1, 1)] + [slab(.0025, bd, bh, (bx + s * bw / 2, by, bh / 2), K) for s in (-1, 1)] + [slab(bw, bd, .003, (bx, by, .0015), K), brandlogo((bx - .07, by - bd / 2 - .002, .15), None, .14 / 5.2), box(bw, .0008, .012, (bx, by - bd / 2 - .0016, .03), M["printgreen"], 0)]
    for s in (-1, 1): bag.append(tube([(bx - .045, by + s * (bd / 2 - .004), bh - .03), (bx - .043, by + s * (bd / 2 - .004), bh + .035), (bx - .02, by + s * (bd / 2 - .004), bh + .06), (bx + .02, by + s * (bd / 2 - .004), bh + .06), (bx + .043, by + s * (bd / 2 - .004), bh + .035), (bx + .045, by + s * (bd / 2 - .004), bh - .03)], .0035, M["cardin"]))
    P.append(Piece(bag)); sx, sy = -.22, -.02                          # sandwich wedge and fries
    P.append(Piece([prism([(sy - .06, 0), (sy + .06, 0), (sy + .06, .105), (sy + .054, .108)], "x", sx - .034, sx + .034, K), prism([(sy - .045, .012), (sy + .052, .012), (sy + .052, .096)], "x", sx - .0346, sx + .0346, M["leaf"]), prism([(sy - .035, .014), (sy + .05, .014), (sy + .05, .088)], "x", sx - .0352, sx + .0352, M["bun"])]))
    fx, fy = .16, -.13; random.seed(3); fr = [box(.0085, .0085, random.uniform(.075, .105), (fx + random.uniform(-.026, .026), fy + random.uniform(-.011, .011), .075), M["cheese"], .001, (random.uniform(-.12, .12), random.uniform(-.2, .2), 0)) for _ in range(26)]
    sc = prism(rounded([(-.03, 0), (.03, 0), (.042, .085), (.02, .074), (0, .07), (-.02, .074), (-.042, .085)], .006), "y", fy - .019, fy - .016, K); sc.location.x = fx; s2 = prism(rounded([(-.03, 0), (.03, 0), (.044, .105), (-.044, .105)], .006), "y", fy + .016, fy + .019, K); s2.location.x = fx
    P.append(Piece([sc, s2, box(.06, .034, .003, (fx, fy, .0015), K, 0), brandlogo((fx - .024, fy - .0204, .035), None, .048 / 5.2)])); P.append(Piece(fr, move=(0, 0, .035), span=(.3, 1))); return P

EXP = dict(fefco=fefco, imc=imc, beverage=beverage, sleeve=sleeve, creative=creative, ecom=ecom, food=food)
