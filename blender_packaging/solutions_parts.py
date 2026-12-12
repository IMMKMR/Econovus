"""High-detail models for the seven solutions. Battery crate and Rackeasy skid follow the client's own product pictures;
the rest are our own illustrative models. Each function returns (pieces, options)."""
from families_kit import *
import families_kit
from families_parts import engine_core
from families_vehicles import body, scaled

def attach(p, objs):
    for o in objs: o.parent = p.root; o.location = Vector(o.location) - p.home; p.objs.append(o)

def extra_materials():
    M["orange"] = principled("orange", hexc("#e2640f"), .4); M["redlabel"] = principled("redlabel", hexc("#c8242b"), .55)
    M["skid"] = cast("skid", "#2f9b2a", .36, .15, 260, .06, .06); M["skidyellow"] = principled("skidyellow", hexc("#e6cf1a"), .5); M["skidred"] = principled("skidred", hexc("#c81f1f"), .45)
    M["paint"] = principled("paint", hexc("#1d5c86"), .26, .55, Clearcoat=1, Clearcoat_Roughness=.05)
    M["steelgreen"] = cast("steelgreen", "#1a7a4c", .45, .25, 220, .1); M["steelgreen2"] = cast("steelgreen2", "#14603c", .5, .25, 220, .1)
    M["xc"] = principled("xc", hexc("#1a7a4c"), .42, .2); ALPHA["front"].append((M["xc"].node_tree.nodes["Principled BSDF"].inputs["Alpha"], 1.3))
    M["jack"] = principled("jack", hexc("#e3b40c"), .34, .1, Clearcoat=.6); M["binblue"] = cast("binblue", "#2b5f9e", .45, 0, 300, .08)
    M["film"] = principled("film", (.97, 1, .99), .05, 0, IOR=1.4); ALPHA["film"] = [M["film"].node_tree.nodes["Principled BSDF"].inputs["Alpha"]]
    M["line"] = emissive("line", "#1b7a4f" if families_kit.LIGHT else "#c8e030", 1.0 if families_kit.LIGHT else 1.6); M["line2"] = emissive("line2", "#2d9c86" if families_kit.LIGHT else "#1d9578", .9 if families_kit.LIGHT else 1.6)
    M["tape"] = principled("tape", hexc("#b98f5c"), .22, 0, Clearcoat=.5)

# ───────────── labels on the front (-y) face ─────────────
def flat(poly, y, mat, d=.0012): return prism(poly, "y", y - d, y, mat)

def class9(cx, cz, y, s):
    """dangerous-goods diamond"""
    D = lambda k: [(cx, cz - k), (cx + k, cz), (cx, cz + k), (cx - k, cz)]
    o = [flat(D(s), y, M["white"]), flat(D(s * .95), y - .0012, M["ink"], .0004), flat(D(s * .91), y - .0016, M["white"], .0004)]
    for i in range(-3, 4):
        u = i * s * .235; w = s * .06; k = s * .86
        if abs(u) + w < k: o.append(flat([(cx + u - w, cz + s * .1), (cx + u + w, cz + s * .1), (cx + u + w, cz + k - abs(u + w)), (cx + u - w, cz + k - abs(u - w))], y - .002, M["ink"], .0004))
    for i, (dx, h) in enumerate(((-.2, .17), (-.05, .23), (.1, .15))): o.append(flat([(cx + s * (dx - .05), cz - s * .3), (cx + s * (dx + .05), cz - s * .3), (cx + s * (dx + .05), cz - s * (.3 - h)), (cx + s * (dx - .05), cz - s * (.3 - h))], y - .002, M["ink"], .0004))
    o.append(text("9", (cx, y - .0024, cz - s * .62), (rad(90), 0, 0), s * .28, M["ink"], .0002, "CENTER")); return o

def un_label(cx, cz, y, w):
    h = w * .95; o = [flat([(cx - w / 2, cz - h / 2), (cx + w / 2, cz - h / 2), (cx + w / 2, cz + h / 2), (cx - w / 2, cz + h / 2)], y, M["white"])]; n = 11; b = w * .07
    for i in range(n):                                          # red hatched border
        u = -w / 2 + w * (i + .25) / n; q = w / n * .5
        for zz in (cz - h / 2, cz + h / 2 - b): o.append(flat([(cx + u, zz), (cx + u + q, zz), (cx + u + q + b * .5, zz + b), (cx + u + b * .5, zz + b)], y - .0012, M["redlabel"], .0004))
        v = -h / 2 + h * (i + .25) / n; q = h / n * .5
        for xx in (cx - w / 2, cx + w / 2 - b): o.append(flat([(xx, cz + v), (xx + b, cz + v), (xx + b, cz + v + q), (xx, cz + v + q)], y - .0012, M["redlabel"], .0004))
    for dx, bw, bh in ((-.25, .05, .3), (-.13, .038, .22), (-.03, .034, .17), (.09, .05, .21)): o.append(flat(rounded([(cx + w * (dx - bw), cz + w * .02), (cx + w * (dx + bw), cz + w * .02), (cx + w * (dx + bw), cz + w * (.02 + bh)), (cx + w * (dx - bw), cz + w * (.02 + bh))], w * .02), y - .0016, M["ink"], .0004))
    o.append(flat([(cx + w * .2, cz + w * .1), (cx + w * .3, cz + w * .1), (cx + w * .33, cz + w * .2), (cx + w * .27, cz + w * .34), (cx + w * .25, cz + w * .22), (cx + w * .2, cz + w * .26)], y - .0016, M["ink"], .0004))
    o.append(text("UN 3480", (cx, y - .002, cz - h * .3), (rad(90), 0, 0), w * .2, M["ink"], .0002, "CENTER")); return o

def straps(xs, z0, H, W, mat=None, up=.0):
    o = []
    for x in xs:
        o += strap(x, z0, H, W, mat or M["strap"]); o.append(box(.042, .012, .03, (x, -W / 2 - .008, z0 + H * .55), M["steel"], .002))
    return o

# ───────────── 01 battery ─────────────
def battery():
    z0 = .13; L, W, H = 1.3, .86, .42; top = z0
    P = [Piece(timber_pallet(L, W, z0))]
    foam = [box(.16, .13, .05, (sx * .5, sy * .3, top + .03), M["foam"], .008) for sx in (-1, 0, 1) for sy in (-1, 1)] + [box(.04, .4, .14, (sx * .575, 0, top + .1), M["foam"], .008) for sx in (-1, 1)]
    P.append(Piece(foam)); zb = top + .055; BL, BW = 1.04, .66
    rr = lambda l, w, r: rounded([(-l / 2, -w / 2), (l / 2, -w / 2), (l / 2, w / 2), (-l / 2, w / 2)], r)
    tray = [prism(rr(BL - .04, BW - .04, .05), "z", zb, zb + .1, M["alu"]), prism(rr(BL, BW, .06), "z", zb + .1, zb + .112, M["alu"])]
    for i in range(11): tray.append(box(.012, BW + .004, .07, (-BL / 2 + .09 + i * (BL - .18) / 10, 0, zb + .045), M["alu"], .004))
    for i in range(14):
        for s in (-1, 1): tray += bolt((-BL / 2 + .05 + i * (BL - .1) / 13, s * (BW / 2 - .011), zb + .114), "z", .0065)
    for s in (-1, 1):
        for i in range(3): tray += [box(.07, .05, .03, (-.36 + i * .36, s * (BW / 2 + .015), zb + .06), M["iron"], .006), cyl(.012, .034, (-.36 + i * .36, s * (BW / 2 + .025), zb + .06), M["machined"], "z", 24)]
    cool = [prism(rr(BL - .1, BW - .1, .04), "z", zb + .112, zb + .12, M["machined"])]
    path = []
    for i in range(8): y = -BW / 2 + .1 + i * (BW - .2) / 7; path += [(-BL / 2 + .12, y, zb + .124), (BL / 2 - .12, y, zb + .124)][::1 if i % 2 == 0 else -1]
    cool.append(tube(path, .008, M["copper"], smooth_path=False)); cool += [tube([(-BL / 2 + .12, -BW / 2 + .1, zb + .124), (-BL / 2 + .0, -BW / 2 + .06, zb + .125), (-BL / 2 - .05, -BW / 2 + .06, zb + .1)], .011, M["rubber"])]
    mods = []
    for i in range(4):
        for j in range(2):
            x, y = -.345 + i * .23, -.145 + j * .29
            mods += [box(.205, .262, .085, (x, y, zb + .16), M["plastic"], .008), box(.17, .23, .006, (x, y, zb + .205), M["iron"], .002)]
            for k in range(9): mods.append(box(.0035, .232, .07, (x - .08 + k * .02, y, zb + .165), M["alu"], .001))
            mods += [box(.012, .2, .008, (x + s * .088, y, zb + .208), M["copper"], .002) for s in (-1, 1)]
    for j in range(2): mods.append(tube([(-.46, -.145 + j * .29, zb + .207), (-.15, -.14 + j * .29, zb + .209), (.15, -.15 + j * .29, zb + .209), (.46, -.145 + j * .29, zb + .207)], .0085, M["orange"]))
    cz = zb + .118; cov = [prism(rr(BL - .012, BW - .012, .06), "z", cz, cz + .012, M["gloss"]), prism(rr(BL - .06, BW - .06, .07), "z", cz + .012, cz + .105, M["plastic"])]
    cov[1].modifiers.new("bv", "BEVEL").width = .014
    for x in (-.36, -.12, .12, .36):                            # stiffening ribs pressed into the lid
        for s in (-1, 1): cov += [box(.16, .012, .009, (x, s * .24, cz + .107), M["plastic"], .004), box(.012, .13, .009, (x - .085 * s, s * .155, cz + .107), M["plastic"], .004), box(.13, .011, .009, (x, s * .1, cz + .107), M["plastic"], .004, (0, 0, s * rad(24)))]
    cov += [box(BL - .16, .02, .009, (0, 0, cz + .107), M["plastic"], .004)]
    cov += [box(.17, .2, .085, (BL / 2 - .13, .12, cz + .148), M["gloss"], .014), box(.14, .16, .012, (BL / 2 - .13, .12, cz + .194), M["plastic"], .005)]
    for k in range(3): cov += [cyl(.019, .045, (BL / 2 - .035, .06 + k * .055, cz + .145), M["orange"], "x", 32, None, .003), cyl(.0245, .012, (BL / 2 - .042, .06 + k * .055, cz + .145), M["orange"], "x", 6)]
    cov += [box(.12, .075, .0012, (-.3, -.0, cz + .1135), M["skidyellow"], 0)]
    for i in range(12):
        for s in (-1, 1): cov += bolt((-BL / 2 + .07 + i * (BL - .14) / 11, s * (BW / 2 - .018), cz + .014), "z", .0055)
    up = .14
    P += [Piece(tray, move=(0, 0, up), span=(.15, 1)), Piece(cool, move=(0, 0, up + .16), span=(.15, 1)), Piece(mods, move=(0, 0, up + .32), span=(.15, 1)), Piece(cov, move=(0, 0, up + .56), span=(.12, 1))]
    C = crate(L, W, H, z0, lid_up=.98, brand_size=.1); y = -W / 2
    attach(C[0], class9(.02, z0 + .225, y, .115) + un_label(.25, z0 + .225, y, .18)); P += C
    post = []
    for sx in (-1, 1):
        for sy in (-1, 1): post += [box(.075, .014, H - .01, (sx * (L / 2 - .06), sy * (W / 2 - .032), z0 + H / 2), M["pine"], .002), box(.014, .075, H - .01, (sx * (L / 2 - .032), sy * (W / 2 - .06), z0 + H / 2), M["piney"], .002)]
    P.append(Piece(post, move=(0, 0, .0))); return P, {}

# ───────────── gearbox (heavy duty + design) ─────────────
def gear(r, w, n, loc, mat=None):
    o = [lathe([(.014, 0), (r * .42, 0), (r * .46, w * .18), (r * .74, w * .18), (r * .8, 0), (r - .008, 0), (r - .008, w), (r * .8, w), (r * .74, w * .82), (r * .46, w * .82), (r * .42, w), (.014, w), (.014, 0)], mat or M["machined"], loc, "x", max(48, n * 2))]
    for i in range(n):
        a = 2 * math.pi * i / n; o.append(box(w * .96, .011, 2 * math.pi * r / n * .46, (loc[0] + w / 2, loc[1] + (r - .0015) * math.cos(a), loc[2] + (r - .0015) * math.sin(a)), mat or M["machined"], .0012, (a, 0, 0)))
    return o

def gearbox(ox, z):
    """bell housing at -x, output at +x; z is the shaft height"""
    G = {k: [] for k in ("bell", "lower", "gears", "upper", "tail")}; A = M["alu"]
    b = G["bell"]; b += [lathe([(.155, 0), (.172, 0), (.172, .014), (.16, .02), (.15, .06), (.125, .12), (.118, .13), (.104, .13), (.112, .118), (.138, .06), (.15, .014), (.155, 0)], A, (ox - .3, 0, z), "x", 128)]
    for i in range(12): a = 2 * math.pi * i / 12; b.append(box(.11, .008, .03, (ox - .225, .138 * math.cos(a), z + .138 * math.sin(a)), A, .003, (a + rad(90), 0, 0)))
    b += bolt_ring((ox - .278, 0, z), .163, 12, "x", .007) + [cyl(.02, .12, (ox - .28, 0, z), M["machined"], "x", 40)]
    sec = [(-.125, 0), (-.12, -.07), (-.09, -.115), (.09, -.115), (.12, -.07), (.125, 0)]
    G["lower"] += [prism([(y, z + h) for y, h in rounded(sec, .03)], "x", ox - .168, ox + .2, A), box(.38, .285, .014, (ox + .016, 0, z - .004), A, .003), box(.26, .18, .02, (ox + .01, 0, z - .122), M["gloss"], .006)]
    for i in range(7):
        for s in (-1, 1): G["lower"].append(box(.009, .02, .08, (ox - .14 + i * .052, s * .118, z - .052), A, .003, (s * rad(-12), 0, 0)))
    G["lower"] += bolt((ox + .06, -.128, z - .05), "-y", .013) + [box(.07, .09, .035, (ox + .16, 0, z - .145), M["iron"], .008)]
    top = [(-.125, 0), (-.122, .05), (-.085, .105), (.085, .105), (.122, .05), (.125, 0)]
    G["upper"] += [prism([(y, z + h) for y, h in rounded(top, .03)], "x", ox - .168, ox + .2, A), box(.38, .285, .014, (ox + .016, 0, z + .011), A, .003)]
    for i in range(7): G["upper"] += [box(.009, .2, .012, (ox - .14 + i * .052, 0, z + .108), A, .003)] + [box(.009, .02, .07, (ox - .14 + i * .052, s * .114, z + .05), A, .003, (s * rad(22), 0, 0)) for s in (-1, 1)]
    for i in range(7):
        for s in (-1, 1): G["upper"] += bolt((ox - .14 + i * .052, s * .134, z + .02), "z", .0068)
    G["upper"] += [box(.12, .1, .035, (ox + .04, 0, z + .125), A, .008), lathe([(.0, 0), (.032, 0), (.034, .02), (.022, .03), (.012, .034), (.01, .09), (0, .09)], M["iron"], (ox + .04, 0, z + .14), "z", 48)] + bolt_ring((ox + .04, 0, z + .143), .042, 4, "z", .006)
    g = G["gears"]; g += [cyl(.015, .44, (ox + .02, 0, z + .018), M["machined"], "x", 40), cyl(.015, .34, (ox + .01, 0, z - .065), M["steel"], "x", 40)]
    for x, r, w, n in ((-.13, .052, .03, 26), (-.07, .062, .03, 30), (-.01, .045, .03, 22), (.055, .068, .032, 34), (.12, .04, .03, 20)): g += gear(r, w, n, (ox + x, 0, z + .018)) + gear(.104 - r, w, max(12, int((.104 - r) / r * n)), (ox + x, 0, z - .065), M["steel"])
    g += [lathe([(.016, 0), (.034, 0), (.034, .012), (.016, .012)], M["copper"], (ox - .155, 0, z + .018), "x", 48)]
    G["tail"] += [lathe([(.11, 0), (.11, .014), (.085, .022), (.06, .07), (.052, .13), (.056, .135), (.056, .15), (.03, .15)], A, (ox + .2, 0, z), "x", 96), lathe([(0, 0), (.03, 0), (.03, .02), (.055, .022), (.055, .034), (0, .034)], M["machined"], (ox + .345, 0, z), "x", 72)] + bolt_ring((ox + .381, 0, z), .042, 6, "x", .007) + bolt_ring((ox + .217, 0, z), .098, 8, "x", .0065)
    for i in range(8): a = 2 * math.pi * i / 8; G["tail"].append(box(.09, .006, .03, (ox + .26, .068 * math.cos(a), z + .068 * math.sin(a)), A, .002, (a + rad(90), 0, 0)))
    return G

# ───────────── 02 heavy duty ─────────────
def heavy():
    z0 = .13; oz = z0 + .05; L, W, H = 1.42, .8, .68
    P = [Piece(timber_pallet(L, W, z0))]
    P.append(Piece([box(.1, .46, .05, (x, 0, z0 + .025), M["piney"], .004) for x in (-.42, -.06, .4)] + [box(1.2, .06, .035, (0, s * .25, z0 + .018), M["pine"], .004) for s in (-1, 1)] + [slab(.09, .3, .13, (x, 0, z0 + .065), M["board"]) for x in (.36, .56)]))
    post = []
    for sx in (-1, 1):
        for sy in (-1, 1): post += [slab(.11, .022, H - .01, (sx * (L / 2 - .08), sy * (W / 2 - .036), z0 + H / 2), M["board"]), slab(.022, .11, H - .01, (sx * (L / 2 - .036), sy * (W / 2 - .08), z0 + H / 2), M["board"])]
    P.append(Piece(post))
    G = engine_core(-.24, oz); up = .12
    mv = dict(pan=(0, 0, up), block=(0, 0, up + .2), head=(0, 0, up + .34), cover=(0, 0, up + .5), intake=(-.02, -.2, up + .28), front=(-.17, 0, up + .22), rear=(.12, 0, up + .2), turbo=(0, .2, up + .26))
    P += [Piece(G[k], move=mv[k], span=(.18, 1)) for k in G]
    X = gearbox(.385, oz + .24); P += [Piece(X[k], move=m, span=(.15, 1)) for k, m in dict(bell=(.14, 0, .22), lower=(.22, 0, .12), gears=(.22, 0, .3), upper=(.22, 0, .5), tail=(.36, 0, .22)).items()]
    C = crate(L, W, H, z0, lid_up=.84, brand_size=.11); P += C
    P.append(Piece(straps((-.4, .4), z0 - .03, H + .055, W + .04), move=(0, .34, 1.12), span=(0, .7))); return P, {}

# ───────────── 03 returnable: Rackeasy folding steel skid ─────────────
def bars(L, H, pitch, r, loc, axis, mat):
    """welded mesh as one object"""
    vs, fs = [], []
    def rod(a, b, along):
        n = len(vs); d = r
        for p in (a, b):
            for u, v in ((-d, -d), (d, -d), (d, d), (-d, d)): vs.append((p[0], u, p[1] + v) if along == "x" else (p[0] + u, v, p[1]))
        fs.extend([(n + i, n + (i + 1) % 4, n + 4 + (i + 1) % 4, n + 4 + i) for i in range(4)])
    for i in range(int(L / pitch) + 1): x = -L / 2 + i * pitch; rod((x, -H / 2), (x, H / 2), "z")
    for i in range(int(H / pitch) + 1): z = -H / 2 + i * pitch; rod((-L / 2, z), (L / 2, z), "x")
    o = mesh("mesh", vs, fs, mat); o.location = loc
    if axis == "x": o.rotation_euler = (0, 0, rad(90))
    return o

def returnable():
    S, K = M["skid"], M["iron"]; A = 1.0; H = .82; zb = .2; h = A / 2
    base = [box(A - .07, .05, .06, (0, s * (h - .03), zb), S, .004) for s in (-1, 1)] + [box(.05, A - .07, .06, (s * (h - .03), 0, zb), S, .004) for s in (-1, 1)] + [box(.04, A - .1, .045, (x, 0, zb - .005), S, .003) for x in (-.25, 0, .25)]
    for s in (-1, 1): base += [box(.56, .03, .035, (0, s * (h - .03), zb - .13), S, .003)] + [box(.035, .03, .1, (x, s * (h - .03), zb - .08), S, .003) for x in (-.27, 0, .27)]
    for s in (-1, 1): base += [box(.03, .56, .035, (s * (h - .03), 0, zb - .13), S, .003)] + [box(.03, .035, .1, (s * (h - .03), y, zb - .08), S, .003) for y in (-.27, .27)]
    posts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (h - .032), sy * (h - .032)
            posts += [box(.066, .066, H + .12, (x, y, zb + (H + .12) / 2 - .09), S, .005), box(.05, .05, .03, (x, y, zb + H + .042), S, .006), lathe([(0, 0), (.02, 0), (.02, .02), (.008, .04), (0, .04)], K, (x, y, zb + H + .055), "z", 32)]
            f = lathe([(.03, 0), (.032, 0), (.058, -.075), (.058, -.085), (.03, -.085)], M["skidred"], (x, y, zb - .09), "z", 4, 10); f.rotation_euler = (0, 0, rad(45)); posts.append(f)
            for k in (.12, .5): posts += [cyl(.011, .09, (x - sx * .04, y - sy * .0, zb + k), K, "y", 20), box(.03, .075, .05, (x - sx * .012, y, zb + k), S, .004)]
    deck = [box(A - .1, A - .1, .012, (0, 0, zb + .036), M["skidyellow"], .003)] + [box(.004, A - .12, .002, (-.4 + i * .1, 0, zb + .043), M["skidyellow"], 0) for i in range(9)]
    def panel(axis, s, z1, z2):
        o = []; L = A - .14; c = (z1 + z2) / 2; off = s * (h - .032); P = lambda u, z: (u, off, z) if axis == "y" else (off, u, z)
        D = lambda l, hh: (l, .036, hh) if axis == "y" else (.036, l, hh)
        for z in (z1, z2): o.append(box(*D(L, .036), P(0, z), S, .004))
        for u in (-L / 2 + .018, 0, L / 2 - .018): o.append(box(*D(.036, z2 - z1), P(u, c), S, .004))
        o.append(bars(L - .05, z2 - z1 - .03, .0235, .0015, P(0, c), axis, M["steel"]))
        for u in (-1, 1):
            o += [box(*D(.05, .03), P(u * (L / 2 - .05), z2 + .03), K, .004), cyl(.006, .13, P(u * (L / 2 - .02), z2 + .034), M["gold"], "x" if axis == "y" else "y", 16)]
        return o
    mid = zb + .4; tp = zb + H - .04; lo = zb + .07
    bins = []
    for i in range(2):
        for j in range(2):
            for k in range(2):
                x, y, z = -.215 + i * .43, -.215 + j * .43, zb + .045 + k * .2; B = M["binblue"]; q = []
                q += [box(.39, .39, .012, (x, y, z + .008), B, .003)] + [box(.4, .012, .175, (x, y + s * .194, z + .09), B, .003) for s in (-1, 1)] + [box(.012, .4, .175, (x + s * .194, y, z + .09), B, .003) for s in (-1, 1)]
                q += [box(.415, .024, .014, (x, y + s * .197, z + .172), B, .004) for s in (-1, 1)] + [box(.024, .415, .014, (x + s * .197, y, z + .172), B, .004) for s in (-1, 1)]
                for t in range(5): q += [box(.009, .012, .14, (x - .15 + t * .075, y + s * .202, z + .085), B, .002) for s in (-1, 1)] + [box(.012, .009, .14, (x + s * .202, y - .15 + t * .075, z + .085), B, .002) for s in (-1, 1)]
                q += [box(.12, .003, .05, (x, y - .2085, z + .1), M["white"], .001)]
                for a in range(3):
                    for b in range(3): q += [lathe([(.014, 0), (.048, 0), (.05, .01), (.05, .05), (.03, .056), (.026, .09), (.014, .09), (.014, 0)], M["machined"], (x - .118 + a * .118, y - .118 + b * .118, z + .03), "z", 40)]
                bins.append(Piece(q, move=((i - .5) * .16, (j - .5) * .16, .5 + k * .3), span=(.15, 1)))
    P = [Piece(base), Piece(deck, move=(0, 0, .12), span=(.1, .8)), Piece(posts)] + bins
    P += [Piece(panel("y", -1, lo, mid - .02), move=(0, -.34, -.02), span=(.05, .75)), Piece(panel("y", -1, mid + .02, tp), move=(0, -.34, .0), span=(.0, .7)), Piece(panel("x", -1, lo, tp), move=(-.34, 0, 0), span=(.1, .8)), Piece(panel("y", 1, lo, tp), move=(0, .22, 0), span=(.1, .8)), Piece(panel("x", 1, lo, tp), move=(.22, 0, 0), span=(.1, .8))]
    return P, {}

# ───────────── 04 design & engineering ─────────────
def design():
    z = .34; L, W, H = 1.06, .66, .62; G = gearbox(.0, z); X, Y = M["line"], M["line2"]
    P = [Piece(G[k], move=m, span=(.2, 1)) for k, m in dict(bell=(-.17, 0, .1), lower=(0, 0, .02), gears=(0, 0, .26), upper=(0, 0, .5), tail=(.17, 0, .1)).items()]
    P.append(Piece([slab(.07, .34, .19, (x, 0, .125), M["board"]) for x in (-.1, .15)] + [slab(.62, .42, .03, (.02, 0, .018), M["board"])]))
    def edges(l, w, h, z0, r=.0028):
        c = [(sx * l / 2, sy * w / 2) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; o = []
        for i in range(4): a, b = c[i], c[(i + 1) % 4]; o += [tube([(*a, z0), (*b, z0)], r, X, smooth_path=False), tube([(*a, z0 + h), (*b, z0 + h)], r, X, smooth_path=False), tube([(*a, z0), (*a, z0 + h)], r, X, smooth_path=False)]
        return o
    P.append(Piece(edges(L, W, H, .004), noframe=False))
    def dim(a, b, t):
        a, b, t = Vector(a), Vector(b), Vector(t); d = (b - a).normalized() * .035; o = [tube([a, b], .0022, Y, smooth_path=False)]
        for p, s in ((a, 1), (b, -1)): o += [tube([p - t, p + t], .0022, Y, smooth_path=False), tube([p + d * s + t * .4, p, p + d * s - t * .4], .0022, Y, smooth_path=False)]
        return o
    P.append(Piece(dim((-L / 2, -W / 2 - .12, .004), (L / 2, -W / 2 - .12, .004), (0, .04, 0)) + dim((L / 2 + .12, -W / 2, .004), (L / 2 + .12, W / 2, .004), (.04, 0, 0)) + dim((-L / 2 - .12, -W / 2, .004), (-L / 2 - .12, -W / 2, H), (.04, 0, 0))))
    g = []
    for i in range(-12, 13):
        k = abs(i) % 4 == 0; r = .0016 if k else .0007
        g += [tube([(i * .075, -.9, .002), (i * .075, .9, .002)], r, Y, smooth_path=False), tube([(-.9, i * .075, .002), (.9, i * .075, .002)], r, Y, smooth_path=False)]
    P.append(Piece(g, noframe=True))
    P.append(Piece([tube([(-.62, 0, z + .1), (.68, 0, z + .1)], .0016, X, smooth_path=False)], noframe=True))
    P += crate(L, W, H, .004, lid_up=.62, brand_size=.08); return P, {"el": 24}

# ───────────── 05 expendable ─────────────
def carton(x, y, z, l, w, h, front):
    o = [box(l, w, h, (x, y, z + h / 2), M["board"], .004), box(l + .0012, .052, h * .0 + .0014, (x, y, z + h + .0003), M["tape"], 0)] + [box(.0014, .052, .07, (x + s * l / 2, y, z + h - .035), M["tape"], 0) for s in (-1, 1)]
    o += [box(l, .0022, .0012, (x, y + s * .0, z + h + .0002), M["edge"], 0) for s in (0,)]
    for s in (-1, 1): o.append(box(.0012, .002, h, (x + s * l / 2, y, z + h / 2), M["edge"], 0))
    if front: f = y - w / 2; o += marks(x + l / 2 - .13, z + h * .68, f, .8) + label(x + l / 2 - .1, z + h * .27, f, .11) + [brandlogo((x - l / 2 + .078, f - .0005, z + h * .42), (rad(90), 0, 0), .05, M["green_t"], .0005)]
    return o

def expendable():
    z0 = .13; L, W = 1.16, .92; P = [Piece(paper_feet(L, W, z0))]; l, w, h = (L - .06) / 2, (W - .06) / 2, .32
    for k in range(2):
        P.append(Piece([slab(L - .05, W - .05, .006, (0, 0, z0 + .003 + k * (h + .008)), M["board"])], move=(0, 0, .12 + k * .42), span=(.15, 1)))
        for i in range(2):
            for j in range(2): P.append(Piece(carton((i - .5) * (l + .004), (j - .5) * (w + .004), z0 + .008 + k * (h + .008), l, w, h, j == 0), move=((i - .5) * .3, (j - .5) * .3, .2 + k * .42), span=(.15, 1)))
    T = 2 * h + .03; cb = []
    for sx in (-1, 1):
        for sy in (-1, 1): cb.append(Piece([box(.07, .006, T, (sx * (L / 2 - .057), sy * (W / 2 - .022), z0 + T / 2), M["paper"], .001), box(.006, .07, T, (sx * (L / 2 - .022), sy * (W / 2 - .057), z0 + T / 2), M["paper"], .001)], move=(sx * .2, sy * .2, .06), span=(.05, .8)))
    P += cb; zt = z0 + T
    P.append(Piece([slab(L - .02, W - .02, .02, (0, 0, zt + .008), M["board"])] + [slab(L - .02, .012, .06, (0, s * (W / 2 - .012), zt - .015), M["board"]) for s in (-1, 1)] + [slab(.012, W - .04, .06, (s * (L / 2 - .012), 0, zt - .015), M["board"]) for s in (-1, 1)], move=(0, .2, .86), span=(0, .8)))
    P.append(Piece(straps((-.185, .37), z0 - .02, T + .045, W + .012, M["green"]), move=(0, .2, 1.02), span=(0, .7)))
    f = box(L + .02, W + .02, T + .05, (0, 0, z0 + T / 2 + .0), M["film"], .02); P.append(Piece([f], noframe=True)); return P, {"film": f}

# ───────────── 06 CKD / SKD / CBU ─────────────
def car_wheel(loc, s):
    R, w = .33, .22; o = []; x, y, z = loc; ax = "-y" if s < 0 else "y"
    o.append(lathe([(.225, -w / 2 + .02)] + [(R - .03 + .03 * math.sin(rad(a)) if 0 else R - .035 + .035 * math.cos(rad(a)), (w / 2) * math.sin(rad(a))) for a in range(-85, 86, 10)] + [(.225, w / 2 - .02), (.225, -w / 2 + .02)], M["rubber"], (x, y, z), ax, 112, 50))
    for k in (-.055, -.018, .018, .055): o.append(lathe([(R - .004, k - .004), (R + .0012, k - .004), (R + .0012, k + .004), (R - .004, k + .004)], M["plastic"], (x, y, z), ax, 112))
    o.append(lathe([(.226, -.09), (.232, -.1), (.232, .1), (.226, .1), (.205, .085), (.2, 0), (.205, -.085), (.226, -.09)], M["machined"], (x, y, z), ax, 112))
    for i in range(5):
        for d in (-.17, .17):
            a = 2 * math.pi * i / 5 + d; a2 = 2 * math.pi * i / 5 + d * 1.35; p = lambda r, b, t: (x + r * math.cos(b), y + s * t, z + r * math.sin(b))
            o.append(tube([p(.05, a, .075), p(.12, (a + a2) / 2, .085), p(.212, a2, .08)], .0165, M["machined"]))
    o += [lathe([(0, 0), (.062, 0), (.066, .01), (.06, .03), (.03, .038), (0, .038)], M["gloss"], (x, y + s * .06, z), ax, 64), lathe([(.07, -.012), (.15, -.012), (.15, .012), (.07, .012)], M["iron"], (x, y, z), ax, 96)] + bolt_ring((x, y + s * .098, z), .042, 5, ax, .0085)
    return o

def ckd():
    z1, z2 = M["zinc"], M["zincdark"]; M["zinc"] = M["paint"]; B = body(); M["zinc"], M["zincdark"] = z1, z2
    s, z = .42, .195; cr, P = B[-5:], B[:-5]; up = .2
    for x, nx in ((-1.39, -1), (1.33, 1)):
        for sy in (-1, 1): P.append(scaled(Piece(car_wheel((x, sy * .76, .31), sy), move=(nx * .06, sy * (.3 if sy < 0 else .12), .08), span=(.2, 1)), s, z))
    G = engine_core(0, 0); eng = [o for k in G for o in G[k]]; e = Piece(eng, move=(-.1, 0, up + .62), span=(.2, 1)); e.root.scale = (.5, .5, .5); e.root.rotation_euler = (0, 0, rad(90)); e.home = Vector((-.56, 0, .235)); P.append(e)
    cr[4].move.z += .2; return P + cr, {}

# ───────────── 07 onsite ─────────────
def corrugated(L, H, loc, axis, mat, n=26, d=.022):
    """trapezoidal sheet: axis y = side wall (runs along x), x = end wall, z = roof"""
    pts = []
    for i in range(n):
        p = L / n; x = -L / 2 + i * p; pts += [(x, 0), (x + p * .3, 0), (x + p * .5, d), (x + p * .8, d)]
    pts.append((L / 2, 0)); vs, fs = [], []
    for u, v in pts:
        for h in (-H / 2, H / 2): vs.append({"y": (u, v, h), "x": (v, u, h), "z": (u, h, v)}[axis])
    for i in range(len(pts) - 1): fs.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    o = mesh("corr", vs, fs, mat, smooth_angle=20); m = o.modifiers.new("s", "SOLIDIFY"); m.thickness = .004; o.location = loc; return o

def shut_crate(x, y, z, l, w, h):
    o = timber_pallet(l, w, .1)
    for q in o: q.location = Vector(q.location) + Vector((x, y, z))
    o += [slab(l, w, h, (x, y, z + .1 + h / 2), M["board"]), slab(l + .02, w + .02, .035, (x, y, z + .1 + h), M["board"])]; f = y - w / 2
    o += marks(x + l / 2 - .13, z + .1 + h * .7, f, .85) + label(x + l / 2 - .11, z + .1 + h * .28, f, .12) + [brandlogo((x - .155, f - .0005, z + .1 + h * .42), (rad(90), 0, 0), .06, M["green_t"], .0005)]
    for sx in (-.28, .28):
        for q in strap(x + l * sx, z + .07, h + .052, w + .022): q.location.y += y; o.append(q)
    return o

def onsite():
    G, D = M["steelgreen"], M["steelgreen2"]; L, W, H = 2.35, .96, 1.0; zf = .1; hL, hW = L / 2, W / 2
    fr = [box(L, .05, .07, (0, s * (hW - .025), zf - .035), D, .004) for s in (-1, 1)] + [box(.04, W - .1, .05, (-hL + .1 + i * (L - .2) / 11, 0, zf - .04), D, .003) for i in range(12)] + [box(L, .05, .045, (0, s * (hW - .025), zf + H), D, .004) for s in (-1, 1)]
    for sx in (-1, 1):
        fr += [box(.05, W - .04, .05, (sx * (hL - .025), 0, zf + H), D, .004), box(.05, W - .04, .05, (sx * (hL - .025), 0, zf - .03), D, .004)]
        for sy in (-1, 1):
            fr.append(box(.06, .06, H, (sx * (hL - .03), sy * (hW - .03), zf + H / 2), D, .005))
            for z in (zf - .04, zf + H + .002): c = box(.085, .075, .066, (sx * (hL - .036), sy * (hW - .032), z), M["iron"], .005); fr += [c, cyl(.017, .08, (sx * (hL - .036), sy * (hW - .032), z), M["plastic"], "y", 24)]
    floor = [box(L - .1, (W - .1) / 7 * .97, .02, (0, -hW + .05 + (W - .1) / 7 * (i + .5), zf + .01), M["pine"], .002) for i in range(7)]
    back = [corrugated(L - .12, H - .04, (0, hW - .03, zf + H / 2), "y", G, 30)]; end = [corrugated(W - .12, H - .04, (hL - .03, 0, zf + H / 2), "x", G, 12)]; roof = [corrugated(L - .06, W - .06, (0, 0, zf + H + .012), "z", G, 34, .014)]
    front = [corrugated(L - .12, H - .04, (0, -hW + .012, zf + H / 2), "y", M["xc"], 30)]; front[0].data.materials.append(M["xc"])
    tx = brandlogo((-.42, -hW + .004, zf + H * .46), (rad(90), 0, 0), .2, M["white"], .001); front.append(tx)
    P = [Piece(fr), Piece(floor), Piece(back, move=(0, .0, 0)), Piece(end), Piece(front, move=(0, -.14, -zf + .03), fold=((0, -hW, zf), "x", 1), span=(.1, .8)), Piece(roof, move=(0, .2, .42), span=(0, .75))]
    for sy in (-1, 1):                                          # doors, already open, with lock rods
        d = [box(.03, hW - .03, H - .05, (-hL, sy * (hW / 2 + .0), zf + H / 2), G, .004)] + [box(.012, hW - .09, .2, (-hL - .016, sy * hW / 2, zf + .19 + i * .31), D, .006) for i in range(3)]
        for k in (.14, .34): d += [cyl(.0095, H + .02, (-hL - .035, sy * k, zf + H / 2), M["machined"], "z", 20)] + [box(.03, .035, .03, (-hL - .028, sy * k, zf + t), M["iron"], .004) for t in (.12, .4, .72, .92)] + [box(.018, .13, .02, (-hL - .05, sy * (k - .02), zf + .42), M["machined"], .004)]
        p = Piece(d, fold=((-hL, sy * hW, zf), "z", 0)); p.root.rotation_euler = (0, 0, rad(-sy * 108)); p.static = True; P.append(p)
    for i in range(3): P.append(Piece(shut_crate(.73 - i * .72, 0, zf + .022, .66, .7, .56), move=((1 - i) * .1, 0, .22), span=(.2, 1)))
    P.append(Piece(shut_crate(-hL - .86, -.0, .05, .66, .7, .56), move=(-.14, 0, .0), span=(.2, 1)))
    J = M["jack"]; jx, jy = -hL - .86, .0; j = []                # hand pallet truck under the last crate
    for s in (-1, 1): j += [prism(rounded([(jx - .42, .02), (jx + .42, .02), (jx + .42, .045), (jx + .38, .058), (jx - .42, .058)], .008), "y", s * .13 - .04, s * .13 + .04, J), cyl(.022, .05, (jx + .33, s * .13, .024), M["plastic"], "y", 32)]
    j += [prism(rounded([(jx - .55, .05), (jx - .41, .05), (jx - .41, .2), (jx - .46, .24), (jx - .55, .24)], .02), "y", -.17, .17, J), cyl(.032, .14, (jx - .53, 0, .27), M["machined"], "z", 40), cyl(.05, .05, (jx - .56, .045, .05), M["rubber"], "y", 48), cyl(.05, .05, (jx - .56, -.045, .05), M["rubber"], "y", 48), box(.06, .09, .06, (jx - .56, 0, .17), M["iron"], .01)]
    hx = jx - .56; j += [tube([(hx, 0, .2), (hx - .12, 0, .62), (hx - .17, 0, .78)], .015, J), tube([(hx - .17, 0, .78), (hx - .19, -.09, .82), (hx - .23, -.09, .93), (hx - .24, 0, .95), (hx - .23, .09, .93), (hx - .19, .09, .82), (hx - .17, 0, .78)], .013, M["plastic"])]
    P.append(Piece(j, move=(-.14, 0, 0), span=(.2, 1))); return P, {"az": (-34, -22), "el": 23}

SOLUTIONS = dict(battery=battery, heavy=heavy, returnable=returnable, design=design, expendable=expendable, ckd=ckd, onsite=onsite)
