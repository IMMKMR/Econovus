"""The six part families, each returned as a list of Pieces (what moves together)."""
from families_kit import *
from families_vehicles import body, bike, door

# ───────────── torque converter ─────────────
def torque():
    z0 = .15; c = z0 + .03
    P = [Piece(paper_feet(1.0, 1.0, z0))]
    corner = []
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):       # triangular corner posts, as in the client's pack
        a, b = .475, .2
        corner.append(prism([(sx * a, sy * a), (sx * b, sy * a), (sx * a, sy * b)], "z", c - .03, c + .42, M["board"]))
        corner.append(prism([(sx * (a + .001), sy * (a + .001)), (sx * (b + .02), sy * (a + .001)), (sx * (a + .001), sy * (b + .02))], "z", c + .42, c + .424, M["edge"]))
    P.append(Piece(corner, move=(0, 0, .0)))
    R = .36; m = c + .015
    rear = [lathe([(0, 0), (.09, 0), (.1, .012), (.2, .02), (R - .05, .045), (R - .012, .075), (R, .1), (R, .155), (R - .006, .16), (R - .006, .166), (0, .166)], M["iron"], (0, 0, m), segs=160)]
    rear += [lathe([(R - .004, .112), (R + .012, .112), (R + .012, .148), (R - .004, .148)], M["machined"], (0, 0, m), segs=160)]
    teeth = []
    for i in range(120):
        a = 2 * math.pi * i / 120; teeth.append(box(.014, .0085, .034, ((R + .016) * math.cos(a), (R + .016) * math.sin(a), m + .13), M["machined"], .0012, (0, 0, a)))
    P.append(Piece(rear + teeth, move=(0, 0, .1), span=(.15, 1)))
    stator = [lathe([(.1, .0), (.19, .0), (.19, .04), (.1, .04)], M["alu"], (0, 0, m + .175), segs=120)]
    for i in range(22):
        a = 2 * math.pi * i / 22; stator.append(box(.085, .007, .052, (.145 * math.cos(a), .145 * math.sin(a), m + .2), M["machined"], .002, (rad(32), 0, a)))
    stator += [lathe([(.045, 0), (.07, 0), (.07, .055), (.045, .055)], M["machined"], (0, 0, m + .17)), lathe([(.188, .0), (.2, .0), (.2, .05), (.188, .05)], M["alu"], (0, 0, m + .172), segs=120)]
    P.append(Piece(stator, move=(0, 0, .34), span=(.15, 1)))
    turb = [lathe([(.1, .01), (.2, .0), (.3, .03), (.325, .06), (.3, .07), (.2, .045), (.1, .05)], M["alu"], (0, 0, m + .15), segs=140)]
    for i in range(31):
        a = 2 * math.pi * i / 31; turb.append(box(.19, .0045, .035, (.2 * math.cos(a + .05), .2 * math.sin(a + .05), m + .21), M["alu"], .001, (rad(18), 0, a + .25)))
    P.append(Piece(turb, move=(0, 0, .52), span=(.15, 1)))
    f = m + .168; H = .17
    front = [lathe([(R - .004, 0), (R, .006), (R, .06), (R - .01, .085), (R - .05, .115), (.25, .135), (.235, .128), (.2, .128), (.19, .14), (.12, .15), (.1, .145), (.06, .145), (.052, .155), (.052, H + .03), (.045, H + .035), (0, H + .035)], M["zincdark"], (0, 0, f), segs=180)]
    for i in range(28):                                        # cooling ribs pressed into the cover
        a = 2 * math.pi * i / 28; front.append(box(.072, .0065, .009, (.155 * math.cos(a), .155 * math.sin(a), f + .146), M["iron"], .002, (0, rad(9), a)))
    for i in range(6):
        a = 2 * math.pi * i / 6 + .2; p = (.3 * math.cos(a), .3 * math.sin(a), f + .118)
        front += [cyl(.03, .02, p, M["machined"], "z", 40, None, .003), cyl(.014, .046, (p[0], p[1], p[2] + .018), M["machined"], "z", 28, None, .0015)]
        for k in range(5): front.append(cyl(.0152, .0016, (p[0], p[1], p[2] + .02 + k * .0042), M["steel"], "z", 24))
    front += bolt_ring((0, 0, f + .141), .215, 12, "z", .0075)
    front += [box(.05, .03, .006, (.335 * math.cos(1.3), .335 * math.sin(1.3), f + .06), M["machined"], .002, (0, rad(70), 1.3))]
    P.append(Piece(front, move=(0, 0, .74), span=(.1, 1)))
    return P + crate(1.0, 1.0, .46, z0, lid_up=.98)

# ───────────── engine ─────────────
def engine_core(ox=0, oz=0):
    """inline four; pulleys at -x, intake on the -y side. Returns named groups of objects"""
    G = {k: [] for k in ("block", "pan", "head", "cover", "intake", "front", "rear", "turbo")}
    L = .52; z = oz
    b = G["block"]
    b.append(box(L, .25, .23, (ox, 0, z + .24), M["alu"], .016))
    b.append(box(L + .012, .275, .02, (ox, 0, z + .347), M["alu"], .004)); b.append(box(L + .012, .285, .022, (ox, 0, z + .134), M["alu"], .004))
    for i in range(9):
        for s in (-1, 1): b.append(box(.0085, .016, .19, (ox - L / 2 + .035 + i * (L - .07) / 8, s * .131, z + .24), M["alu"], .003))
    for k in (-.045, .03):
        for s in (-1, 1): b.append(box(L - .03, .012, .0085, (ox, s * .13, z + .24 + k), M["alu"], .003))
    for i in range(4): b.append(lathe([(0, 0), (.024, 0), (.027, .006), (.034, .006), (.034, 0)], M["machined"], (ox - .18 + i * .12, -.1385, z + .27), "-y", 48))
    b += [lathe([(0, 0), (.041, 0), (.043, .006), (.043, .075), (.039, .084), (.02, .09), (0, .09)], M["gloss"], (ox + .07, -.135, z + .185), "-y", 64), lathe([(.04, 0), (.05, 0), (.05, .014), (.04, .014)], M["alu"], (ox + .07, -.125, z + .185), "-y", 64)]
    for i in range(20):
        a = 2 * math.pi * i / 20; b.append(box(.004, .02, .004, (ox + .07 + .043 * math.cos(a), -.212, z + .185 + .043 * math.sin(a)), M["gloss"], .001))
    for i in range(10): b += bolt((ox - L / 2 + .03 + i * (L - .06) / 9, -.142, z + .134), "-y", .0055)
    b += [box(.07, .05, .045, (ox - .13, -.155, z + .17), M["iron"], .008), cyl(.018, .05, (ox - .13, -.185, z + .2), M["copper"], "z", 32, None, .002)]
    p = G["pan"]
    p.append(prism(rounded([(ox - L / 2, z + .12), (ox + L / 2, z + .12), (ox + L / 2 - .02, z + .075), (ox + .06, z + .06), (ox + .02, z + .012), (ox - L / 2 + .05, z + .012), (ox - L / 2 + .015, z + .06)], .02), "y", -.115, .115, M["gloss"]))
    p[-1].modifiers.new("bv", "BEVEL").width = .012; p.append(box(L + .01, .28, .009, (ox, 0, z + .119), M["gloss"], .003))
    for i in range(5): p.append(box(.14, .005, .004, (ox - .12, -.117, z + .03 + i * .012), M["gloss"], .0015))
    p += bolt((ox - .12, -.117, z + .022), "-y", .009)
    for i in range(11): p += bolt((ox - L / 2 + .025 + i * (L - .05) / 10, -.134, z + .112), "-z" if False else "z", .0052)
    h = G["head"]
    h.append(box(L, .25, .085, (ox, 0, z + .402), M["alu"], .01)); h.append(box(L + .004, .262, .004, (ox, 0, z + .359), M["copper"], .001))
    h.append(box(L + .008, .265, .015, (ox, 0, z + .44), M["alu"], .004))
    for i in range(4):
        x = ox - .18 + i * .12; h += [box(.075, .02, .06, (x, -.132, z + .402), M["machined"], .006)]; h += bolt((x - .03, -.144, z + .42), "-y", .0055) + bolt((x + .03, -.144, z + .385), "-y", .0055)
    for i in range(3): h.append(box(.02, .03, .05, (ox - .12 + i * .12, -.13, z + .395), M["alu"], .005))
    c = G["cover"]
    c.append(box(L - .01, .232, .06, (ox, 0, z + .478), M["plastic"], .018)); c.append(box(L - .06, .15, .026, (ox, 0, z + .514), M["plastic"], .009))
    for i in range(9): c.append(box(.0065, .13, .009, (ox - .2 + i * .05, 0, z + .53), M["plastic"], .002))
    for i in range(4):
        x = ox - .18 + i * .12; c += [box(.034, .05, .03, (x, .0, z + .54), M["gloss"], .006), box(.022, .03, .018, (x, -.034, z + .541), M["plastic"], .004), tube([(x, -.048, z + .541), (x + .008, -.075, z + .537), (x + .02, -.096, z + .515)], .0042, M["rubber"])]
    c += [cyl(.032, .022, (ox + .215, -.045, z + .52), M["plastic"], "z", 48, None, .004)] + [box(.008, .068, .013, (ox + .215, -.045, z + .536), M["limesolid"], .003)]
    c.append(tube([(ox - .22, -.1, z + .516), (ox - .05, -.103, z + .519), (ox + .12, -.1, z + .519), (ox + .24, -.09, z + .5), (ox + .275, -.04, z + .46)], .0085, M["rubber"]))
    for i in range(7):
        x = ox - .225 + i * .075
        for s in (-1, 1): c += bolt((x, s * .121, z + .456), "z", .0052)
    t = G["intake"]
    for i in range(4):
        x = ox - .18 + i * .12
        t.append(tube([(x, -.135, z + .405), (x, -.2, z + .415), (x + .006, -.262, z + .375), (x + .01, -.272, z + .3), (x + .012, -.246, z + .262)], .0245, M["plastic"], res=16))
        t.append(lathe([(.02, 0), (.038, 0), (.038, .011), (.02, .011)], M["plastic"], (x, -.139, z + .405), "-y", 40))
        for k in range(3): t.append(lathe([(.0245, 0), (.0275, .002), (.0275, .005), (.0245, .007)], M["plastic"], (x + .003 * k, -.18 - .018 * k, z + .414 - .002 * k), "-y", 40))
        t.append(box(.018, .02, .05, (x, -.163, z + .455), M["iron"], .004))
    t.append(lathe([(0, -.25), (.04, -.248), (.052, -.235), (.052, .235), (.04, .248), (0, .25)], M["plastic"], (ox + .01, -.235, z + .262), "x", 64))
    for k in range(9): t.append(lathe([(.051, 0), (.0565, .002), (.0565, .006), (.051, .008)], M["plastic"], (ox - .2 + k * .05, -.235, z + .262), "x", 64))
    t += [tube([(ox - .22, -.168, z + .484), (ox + .22, -.168, z + .484)], .0105, M["machined"], smooth_path=False), cyl(.038, .06, (ox - .285, -.235, z + .262), M["alu"], "x", 48, None, .004), cyl(.046, .014, (ox - .262, -.235, z + .262), M["alu"], "x", 48, None, .003), box(.045, .05, .035, (ox - .285, -.235, z + .312), M["gloss"], .006)]
    t.append(tube([(ox - .31, -.235, z + .262), (ox - .36, -.23, z + .29), (ox - .375, -.16, z + .36), (ox - .36, -.06, z + .42)], .032, M["rubber"], res=20))
    for k in range(5): t.append(tube([(ox - .362 + .003 * k, -.2 + k * .022, z + .318 + k * .0195), (ox - .361 + .003 * k, -.196 + k * .022, z + .3215 + k * .0195)], .0355, M["rubber"], smooth_path=False))
    f = G["front"]; X = ox - L / 2
    f += [box(.03, .24, .33, (X - .014, 0, z + .29), M["alu"], .012), box(.012, .2, .24, (X - .033, 0, z + .3), M["plastic"], .008)]
    f += bolt_ring((X - .032, 0, z + .3), .118, 8, "-x", .006)
    pul = lambda r, w: [(0, 0), (r * .35, 0), (r * .38, .004), (r * .78, .004), (r * .82, 0), (r, 0)] + [(r - (.004 if k % 2 else 0), w * (k + 1) / 8) for k in range(7)] + [(r, w), (r * .8, w), (r * .76, w - .006), (r * .4, w - .006), (r * .36, w + .004), (0, w + .004)]
    PC = [(0, .155, .07), (-.105, .2, .036), (.02, .365, .05), (.1, .25, .028)]
    for y, zz, r in PC: f += [lathe(pul(r, .032), M["steel"] if r > .04 else M["machined"], (X - .04, y, z + zz), "-x", 96)] + bolt((X - .077, y, z + zz), "-x", .012)
    for y, zz, r in (PC[0], PC[2]):
        for i in range(5):
            a = 2 * math.pi * i / 5; f.append(cyl(r * .13, .004, (X - .0695, y + r * .58 * math.cos(a), z + zz + r * .58 * math.sin(a)), M["plastic"], "x", 20))
    belt = []                                                   # serpentine belt: outer tangent loop round the pulleys
    for (y, zz, r), (a0, a1) in zip([PC[0], PC[3], PC[2], PC[1]], ((-120, 5), (-20, 45), (25, 155), (150, 215))):
        for k in range(7): a = rad(a0 + (a1 - a0) * k / 6); belt.append((X - .056, y + (r + .003) * math.cos(a), z + zz + (r + .003) * math.sin(a)))
    f.append(tube(belt, 0, M["rubber"], cyclic=True, smooth_path=False, flat=(.0022, .012)))
    f += [lathe([(0, 0), (.04, 0), (.054, .012), (.056, .02), (.056, .07), (.05, .085), (.03, .092), (0, .092)], M["alu"], (X + .045, -.17, z + .2), "-x", 72)]
    for i in range(16):
        a = 2 * math.pi * i / 16; f.append(box(.03, .004, .011, (X + .0, -.17 + .056 * math.cos(a), z + .2 + .056 * math.sin(a)), M["plastic"], .001, (a, 0, 0)))
    r = G["rear"]; Y = ox + L / 2
    r += [lathe([(0, 0), (.05, 0), (.05, .012), (.14, .012), (.15, .0), (.168, .0), (.168, .02), (.12, .03), (.06, .03), (.055, .024), (0, .024)], M["iron"], (Y + .03, 0, z + .19), "x", 140)]
    for i in range(90):
        a = 2 * math.pi * i / 90; r.append(box(.018, .0085, .0058, (Y + .04, .171 * math.cos(a), z + .19 + .171 * math.sin(a)), M["machined"], .001, (a, 0, 0)))
    r += bolt_ring((Y + .046, 0, z + .19), .034, 8, "x", .006) + bolt_ring((Y + .062, 0, z + .19), .1, 6, "x", .007)
    u = G["turbo"]
    for i in range(4):
        x = ox - .18 + i * .12; u.append(tube([(x, .13, z + .4), (x, .185, z + .4), (x * .6 + ox * .4, .225, z + .37), (ox + .0 + (i - 1.5) * .018, .238, z + .33)], .019, M["rust"], res=14))
        u.append(box(.062, .012, .058, (x, .134, z + .4), M["rust"], .004))
    u += [lathe([(.02, 0), (.05, 0), (.06, .01), (.066, .028), (.06, .046), (.05, .055), (.03, .058), (.028, .09), (.02, .09)], M["rust"], (ox - .005, .245, z + .3), "x", 72), lathe([(.02, 0), (.05, 0), (.062, .01), (.068, .028), (.062, .046), (.05, .052), (.034, .056), (.032, .085), (.024, .085)], M["alu"], (ox - .03, .245, z + .3), "-x", 72), cyl(.03, .05, (ox - .015, .245, z + .3), M["iron"], "x", 40)]
    return G

def engine():
    z0 = .13; oz = z0 + .05
    cr = [box(.1, .4, .05, (x, 0, z0 + .025), M["piney"], .004) for x in (-.2, .2)] + [box(.75, .06, .035, (0, s * .22, z0 + .018), M["pine"], .004) for s in (-1, 1)]
    P = [Piece(timber_pallet(1.0, .78, z0)), Piece(cr)]
    G = engine_core(.03, oz); up = .12
    mv = dict(pan=(0, 0, up), block=(0, 0, up + .2), head=(0, 0, up + .34), cover=(0, 0, up + .5), intake=(-.02, -.2, up + .28), front=(-.2, 0, up + .22), rear=(.2, 0, up + .2), turbo=(0, .2, up + .26))
    P += [Piece(G[k], move=mv[k], span=(.18, 1)) for k in G]
    return P + crate(1.0, .78, .66, z0, lid_up=.8)

# ───────────── rear axle ─────────────
def axle_core(y, z):
    G = {k: [] for k in ("beam", "diff", "drumL", "drumR", "hubL", "hubR")}
    b = G["beam"]; pr = [(.034, -.6), (.034, -.2), (.038, -.17), (.06, -.135), (.1, -.1), (.125, -.06), (.132, 0), (.125, .06), (.1, .1), (.06, .135), (.038, .17), (.034, .2), (.034, .6)]
    b.append(lathe(pr, M["axle"], (0, y, z), "x", 112, 40))
    for s in (-1, 1):
        b += [lathe([(.034, 0), (.066, 0), (.07, .004), (.07, .016), (.066, .02), (.034, .02)], M["axle"], (s * .595, y, z), "x", 72), lathe([(.034, 0), (.042, 0), (.042, .03), (.034, .03)], M["axle"], (s * .24, y, z), "x", 60)]
        b += bolt_ring((s * .59, y, z), .056, 8, "x" if s < 0 else "-x", .0055)
        b += [box(.09, .085, .016, (s * .4, y, z + .042), M["axle"], .003), box(.012, .07, .07, (s * .362, y, z + .012), M["axle"], .003), box(.012, .07, .07, (s * .438, y, z + .012), M["axle"], .003), box(.03, .05, .1, (s * .33, y + .05, z - .04), M["axle"], .006), cyl(.013, .05, (s * .33, y + .06, z - .075), M["machined"], "x", 28)]
        b += [cyl(.009, .12, (s * (.4 + k * .036), y + j * .036, z), M["machined"], "z", 20) for k in (-1, 1) for j in (-1, 1)]
        b.append(tube([(s * .1, y - .04, z + .135), (s * .18, y - .02, z + .07), (s * .3, y - .012, z + .046), (s * .46, y - .01, z + .045), (s * .58, y - .03, z + .06)], .0045, M["copper"]))
    b += [box(.03, .03, .02, (0, y - .05, z + .137), M["copper"], .004), cyl(.008, .03, (.05, y, z + .138), M["machined"], "z", 20)]
    d = G["diff"]                                              # pinion carrier with ribs and a flanged yoke, facing the camera
    d += [lathe([(.145, 0), (.145, .012), (.125, .018), (.1, .03), (.075, .075), (.058, .12), (.05, .13), (.05, .16), (.02, .16)], M["iron"], (0, y - .095, z), "-y", 96)]
    for i in range(8):
        a = 2 * math.pi * i / 8; d.append(box(.06, .07, .0085, (.085 * math.cos(a), y - .14, z + .085 * math.sin(a)), M["iron"], .003, (0, -a, 0)))
    d += bolt_ring((0, y - .11, z), .133, 12, "-y", .0078) + [lathe([(0, 0), (.06, 0), (.06, .012), (.034, .016), (.03, .04), (0, .04)], M["machined"], (0, y - .292, z), "y", 72)] + bolt_ring((0, y - .296, z), .045, 4, "-y", .008)
    for s, dk, hk in ((-1, "drumL", "hubL"), (1, "drumR", "hubR")):
        ax = "x" if s > 0 else "-x"; X = s * .625
        G[dk] += [lathe([(.06, .0), (.13, .0), (.135, .004), (.135, .012), (.142, .012), (.142, .018), (.135, .018), (.135, .03), (.142, .03), (.142, .036), (.135, .036), (.135, .05), (.142, .05), (.142, .056), (.135, .056), (.13, .07), (.07, .078), (.06, .078)], M["iron"], (X, y, z), ax, 128)]
        for i in range(30):
            a = 2 * math.pi * i / 30; G[dk].append(box(.05, .009, .004, (X + s * .035, y + .138 * math.cos(a), z + .138 * math.sin(a)), M["iron"], .001, (a, 0, 0)))
        G[hk] += [lathe([(.0, 0), (.082, 0), (.082, .012), (.045, .018), (.042, .05), (.034, .056), (.02, .056), (.018, .05), (0, .05)], M["machined"], (X + s * .08, y, z), ax, 96)]
        for i in range(5):
            a = 2 * math.pi * i / 5 + .3; p = (X + s * .105, y + .064 * math.cos(a), z + .064 * math.sin(a)); G[hk] += [cyl(.0072, .05, p, M["machined"], "x", 20), cyl(.0125, .008, (X + s * .094, p[1], p[2]), M["steel"], "x", 6)]
    return G

def axle():
    z0 = .13; L, W, H = 1.62, .86, .5
    P = [Piece(timber_pallet(L, W, z0))]
    sad = []                                                    # slotted board saddles
    for x in (-.5, -.16, .16, .5):
        R = .047 if abs(x) > .3 else .075
        pts = [(-W / 2 + .05, z0), (W / 2 - .05, z0), (W / 2 - .05, z0 + .22)]
        for yc in (.18, -.18): pts += [(yc + R, z0 + .22)] + [(yc + R * math.cos(rad(-a)), z0 + .16 + R * math.sin(rad(-a))) for a in range(0, 181, 15)] + [(yc - R, z0 + .22)]
        pts += [(-W / 2 + .05, z0 + .22)]
        for dx in (-.02, 0, .02): sad.append(prism(pts, "x", x + dx - .009, x + dx + .009, M["board"]))
    P.append(Piece(sad))
    for y, up in ((.18, .34), (-.18, .2)):
        G = axle_core(y, z0 + .165); f = y < 0
        mv = dict(beam=(0, 0, up), diff=(0, -.2 if f else 0, up + (.0 if f else 0)), drumL=(-.12 if f else 0, 0, up), drumR=(.12 if f else 0, 0, up), hubL=(-.25 if f else 0, 0, up), hubR=(.25 if f else 0, 0, up))
        P += [Piece(G[k], move=mv[k], span=(.2, 1)) for k in G]
    return P + crate(L, W, H, z0, lid_up=.46)

MODELS = dict(torque=torque, door=door, engine=engine, body=body, axle=axle, bike=bike)
