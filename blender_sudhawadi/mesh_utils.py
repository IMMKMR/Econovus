"""
Shared bmesh & collection geometry utilities for Sudhawadi 3D reconstruction.
Includes batched industrial builders (conveyors, pipe runs, stairs, handrails, cones).
Compatible with Blender 3.6 through 4.x.
"""
import math
import bpy
import bmesh
from mathutils import Vector, Matrix


def get_collection(name, parent=None):
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    if parent is None:
        bpy.context.scene.collection.children.link(col)
    else:
        parent.children.link(col)
    return col


def link_obj(obj, col):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def assign_mat(obj, mat):
    if mat is None:
        return
    if len(obj.data.materials) == 0:
        obj.data.materials.append(mat)
    else:
        obj.data.materials[0] = mat


def _set_smooth(mesh):
    if hasattr(mesh, "polygons"):
        for p in mesh.polygons:
            p.use_smooth = True


def make_box(name, center, size, col, mat=None, rot_z=0.0, rot_euler=None, bevel=0.0):
    """Create a box mesh centered at `center` (x, y, z) with dimensions `size` (dx, dy, dz)."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    if bevel > 0.0:
        max_b = min(abs(size[0]), abs(size[1]), abs(size[2])) * 0.25
        b_amt = min(bevel, max_b)
        if b_amt > 1e-4:
            bmesh.ops.bevel(
                bm,
                geom=list(bm.edges),
                offset=b_amt,
                segments=2,
                affect="EDGES",
                clamp_overlap=True,
            )
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new(name, mesh)
    obj.location = center
    if rot_euler is not None:
        obj.rotation_euler = rot_euler
    else:
        obj.rotation_euler = (0.0, 0.0, rot_z)
    link_obj(obj, col)
    assign_mat(obj, mat)
    return obj


def make_cylinder(name, center, radius, height, col, mat=None, segments=24, axis="Z", smooth=True):
    """Create a cylinder centered at `center` with axis along X, Y, or Z."""
    return make_cone(name, center, radius, radius, height, col, mat=mat, segments=segments, axis=axis, smooth=smooth)


def make_cone(name, center, radius1, radius2, height, col, mat=None, segments=24, axis="Z", smooth=True):
    """Create a cone/frustum/cylinder centered at `center` with axis along X, Y, or Z."""
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm,
        cap_ends=True,
        cap_tris=False,
        segments=segments,
        radius1=radius1,
        radius2=radius2,
        depth=height,
    )
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    if smooth:
        _set_smooth(mesh)

    obj = bpy.data.objects.new(name, mesh)
    obj.location = center
    if axis == "X":
        obj.rotation_euler = (0.0, math.pi * 0.5, 0.0)
    elif axis == "Y":
        obj.rotation_euler = (math.pi * 0.5, 0.0, 0.0)
    link_obj(obj, col)
    assign_mat(obj, mat)
    return obj


def make_pipe_run(name, pts_3d, radius, col, mat=None, segments=12):
    """Create a continuous 3D pipe/duct run through waypoints with spherical elbows in a single mesh."""
    if len(pts_3d) < 2:
        return None
    bm = bmesh.new()
    vecs = [Vector(p) for p in pts_3d]
    z_axis = Vector((0.0, 0.0, 1.0))

    for p1, p2 in zip(vecs[:-1], vecs[1:]):
        diff = p2 - p1
        length = diff.length
        if length < 1e-4:
            continue
        mid = (p1 + p2) * 0.5
        ret = bmesh.ops.create_cone(
            bm,
            cap_ends=True,
            cap_tris=False,
            segments=segments,
            radius1=radius,
            radius2=radius,
            depth=length,
        )
        rot_q = z_axis.rotation_difference(diff.normalized())
        bmesh.ops.rotate(bm, verts=ret["verts"], cent=(0.0, 0.0, 0.0), matrix=rot_q.to_matrix())
        bmesh.ops.translate(bm, verts=ret["verts"], vec=mid)

    # Smooth spherical joints at intermediate bends
    for p in vecs[1:-1]:
        ret = bmesh.ops.create_uvsphere(bm, u_segments=segments, v_segments=max(6, segments // 2), radius=radius * 1.08)
        bmesh.ops.translate(bm, verts=ret["verts"], vec=p)

    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    _set_smooth(mesh)
    obj = bpy.data.objects.new(name, mesh)
    link_obj(obj, col)
    assign_mat(obj, mat)
    return obj


def make_handrail_loop(name, pts_2d, z_base, height, col, mat=None, closed=False, post_spacing=1.8):
    """Build an industrial safety handrail with posts, top rail, mid rail, and kickplate in one mesh."""
    if len(pts_2d) < 2:
        return None
    bm = bmesh.new()
    segs = list(zip(pts_2d[:-1], pts_2d[1:]))
    if closed:
        segs.append((pts_2d[-1], pts_2d[0]))

    def _add_bar(p1, p2, z, thick_y, thick_z):
        v1 = Vector((p1[0], p1[1], 0.0))
        v2 = Vector((p2[0], p2[1], 0.0))
        d = v2 - v1
        L = d.length
        if L < 0.05:
            return
        ang = math.atan2(d.y, d.x)
        mid = (v1 + v2) * 0.5
        r = bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=(L, thick_y, thick_z), verts=r["verts"])
        bmesh.ops.rotate(bm, verts=r["verts"], cent=(0, 0, 0), matrix=Matrix.Rotation(ang, 3, "Z"))
        bmesh.ops.translate(bm, verts=r["verts"], vec=(mid.x, mid.y, z))

    for p1, p2 in segs:
        # Top rail, mid rail, kickplate
        _add_bar(p1, p2, z_base + height, 0.045, 0.045)
        _add_bar(p1, p2, z_base + height * 0.52, 0.035, 0.035)
        _add_bar(p1, p2, z_base + 0.08, 0.025, 0.14)
        # Vertical posts
        v1 = Vector((p1[0], p1[1], 0.0))
        v2 = Vector((p2[0], p2[1], 0.0))
        L = (v2 - v1).length
        n_posts = max(2, int(math.ceil(L / post_spacing)) + 1)
        for i in range(n_posts):
            t = i / max(1, n_posts - 1)
            px = p1[0] + (p2[0] - p1[0]) * t
            py = p1[1] + (p2[1] - p1[1]) * t
            r = bmesh.ops.create_cube(bm, size=1.0)
            bmesh.ops.scale(bm, vec=(0.045, 0.045, height), verts=r["verts"])
            bmesh.ops.translate(bm, verts=r["verts"], vec=(px, py, z_base + height * 0.5))

    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    link_obj(obj, col)
    assign_mat(obj, mat)
    return obj


def make_stairs(name, start_xy, end_xy, z_bot, z_top, width, col, mat_steel, mat_rail):
    """Build industrial steel stairs with treads, twin stringers, and safety yellow side rails."""
    v0 = Vector((start_xy[0], start_xy[1], 0.0))
    v1 = Vector((end_xy[0], end_xy[1], 0.0))
    d = v1 - v0
    run_len = d.length
    rise = z_top - z_bot
    if run_len < 0.2 or rise < 0.2:
        return
    ang_z = math.atan2(d.y, d.x)
    dir_v = d.normalized()
    perp_v = Vector((-dir_v.y, dir_v.x, 0.0))

    bm_steel = bmesh.new()
    n_steps = max(4, int(round(rise / 0.21)))
    tread_d = run_len / n_steps
    for i in range(n_steps):
        t = (i + 0.5) / n_steps
        p = v0 + dir_v * (run_len * t)
        tz = z_bot + rise * ((i + 1) / n_steps)
        r = bmesh.ops.create_cube(bm_steel, size=1.0)
        bmesh.ops.scale(bm_steel, vec=(tread_d * 0.95, width, 0.04), verts=r["verts"])
        bmesh.ops.rotate(bm_steel, verts=r["verts"], cent=(0, 0, 0), matrix=Matrix.Rotation(ang_z, 3, "Z"))
        bmesh.ops.translate(bm_steel, verts=r["verts"], vec=(p.x, p.y, tz))

    # Twin sloped stringers
    slope_len = math.hypot(run_len, rise)
    pitch = math.atan2(rise, run_len)
    mid_xy = (v0 + v1) * 0.5
    mid_z = (z_bot + z_top) * 0.5
    for side in (-width * 0.52, width * 0.52):
        off = perp_v * side
        r = bmesh.ops.create_cube(bm_steel, size=1.0)
        bmesh.ops.scale(bm_steel, vec=(slope_len, 0.06, 0.22), verts=r["verts"])
        rot_m = Matrix.Rotation(ang_z, 3, "Z") @ Matrix.Rotation(-pitch, 3, "Y")
        bmesh.ops.rotate(bm_steel, verts=r["verts"], cent=(0, 0, 0), matrix=rot_m)
        bmesh.ops.translate(bm_steel, verts=r["verts"], vec=(mid_xy.x + off.x, mid_xy.y + off.y, mid_z))

    m1 = bpy.data.meshes.new(f"{name}_Steel")
    bm_steel.to_mesh(m1)
    bm_steel.free()
    o1 = bpy.data.objects.new(f"{name}_Steel", m1)
    link_obj(o1, col)
    assign_mat(o1, mat_steel)

    # Side safety rails
    bm_rail = bmesh.new()
    for side in (-width * 0.52, width * 0.52):
        off = perp_v * side
        r = bmesh.ops.create_cube(bm_rail, size=1.0)
        bmesh.ops.scale(bm_rail, vec=(slope_len, 0.04, 0.04), verts=r["verts"])
        rot_m = Matrix.Rotation(ang_z, 3, "Z") @ Matrix.Rotation(-pitch, 3, "Y")
        bmesh.ops.rotate(bm_rail, verts=r["verts"], cent=(0, 0, 0), matrix=rot_m)
        bmesh.ops.translate(bm_rail, verts=r["verts"], vec=(mid_xy.x + off.x, mid_xy.y + off.y, mid_z + 0.95))
        for t in (0.05, 0.5, 0.95):
            p = v0 + dir_v * (run_len * t) + off
            pz = z_bot + rise * t
            pr = bmesh.ops.create_cube(bm_rail, size=1.0)
            bmesh.ops.scale(bm_rail, vec=(0.04, 0.04, 0.95), verts=pr["verts"])
            bmesh.ops.translate(bm_rail, verts=pr["verts"], vec=(p.x, p.y, pz + 0.48))

    m2 = bpy.data.meshes.new(f"{name}_Rails")
    bm_rail.to_mesh(m2)
    bm_rail.free()
    o2 = bpy.data.objects.new(f"{name}_Rails", m2)
    link_obj(o2, col)
    assign_mat(o2, mat_rail)


def add_roller_lane_to_bmesh(bm_frame, bm_rollers, x0, y0, x1, y1, z_floor, z_top, width, roller_pitch=0.22):
    """Append a NEPTEK powered roller conveyor segment into shared frame + roller bmeshes."""
    v0 = Vector((x0, y0, 0.0))
    v1 = Vector((x1, y1, 0.0))
    d = v1 - v0
    L = d.length
    if L < 0.2:
        return
    ang = math.atan2(d.y, d.x)
    dir_v = d.normalized()
    perp_v = Vector((-dir_v.y, dir_v.x, 0.0))
    mid = (v0 + v1) * 0.5
    rot_z = Matrix.Rotation(ang, 3, "Z")
    leg_h = max(0.15, z_top - z_floor - 0.06)

    # Twin C-channel side rails
    for side in (-width * 0.5, width * 0.5):
        off = perp_v * side
        r = bmesh.ops.create_cube(bm_frame, size=1.0)
        bmesh.ops.scale(bm_frame, vec=(L, 0.06, 0.14), verts=r["verts"])
        bmesh.ops.rotate(bm_frame, verts=r["verts"], cent=(0, 0, 0), matrix=rot_z)
        bmesh.ops.translate(bm_frame, verts=r["verts"], vec=(mid.x + off.x, mid.y + off.y, z_top - 0.03))

    # Support legs + cross-ties every 2.2 m
    n_legs = max(2, int(math.ceil(L / 2.2)) + 1)
    for i in range(n_legs):
        t = i / max(1, n_legs - 1)
        p = v0 + dir_v * (L * t)
        for side in (-width * 0.48, width * 0.48):
            off = perp_v * side
            r = bmesh.ops.create_cube(bm_frame, size=1.0)
            bmesh.ops.scale(bm_frame, vec=(0.06, 0.06, leg_h), verts=r["verts"])
            bmesh.ops.translate(bm_frame, verts=r["verts"], vec=(p.x + off.x, p.y + off.y, z_floor + leg_h * 0.5))
        # Cross tie
        cr = bmesh.ops.create_cube(bm_frame, size=1.0)
        bmesh.ops.scale(bm_frame, vec=(0.05, width * 0.94, 0.05), verts=cr["verts"])
        bmesh.ops.rotate(bm_frame, verts=cr["verts"], cent=(0, 0, 0), matrix=rot_z)
        bmesh.ops.translate(bm_frame, verts=cr["verts"], vec=(p.x, p.y, z_floor + leg_h * 0.35))

    # Galvanized steel rollers (8-sided cylinders for clean highlights + fast build)
    n_rolls = max(2, int(L / roller_pitch))
    rot_roll = rot_z @ Matrix.Rotation(math.pi * 0.5, 3, "X")
    for i in range(n_rolls):
        t = (i + 0.5) / n_rolls
        p = v0 + dir_v * (L * t)
        rr = bmesh.ops.create_cone(
            bm_rollers,
            cap_ends=True,
            cap_tris=False,
            segments=8,
            radius1=0.032,
            radius2=0.032,
            depth=width - 0.08,
        )
        bmesh.ops.rotate(bm_rollers, verts=rr["verts"], cent=(0, 0, 0), matrix=rot_roll)
        bmesh.ops.translate(bm_rollers, verts=rr["verts"], vec=(p.x, p.y, z_top))


def extrude_polygon(name, pts_2d, z_bottom, z_top, col, mat=None):
    """Extrude a closed 2D polygon [(x, y), ...] from z_bottom to z_top."""
    if len(pts_2d) < 3:
        return None
    pts = list(pts_2d)
    if (Vector(pts[0]) - Vector(pts[-1])).length < 1e-4:
        pts = pts[:-1]
    if len(pts) < 3:
        return None

    bm = bmesh.new()
    bot_verts = [bm.verts.new((x, y, z_bottom)) for x, y in pts]
    try:
        bot_face = bm.faces.new(bot_verts)
    except ValueError:
        bm.free()
        return None

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    res = bmesh.ops.extrude_face_region(bm, geom=[bot_face])
    ext_verts = [g for g in res["geom"] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=ext_verts, vec=(0.0, 0.0, z_top - z_bottom))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new(name, mesh)
    link_obj(obj, col)
    assign_mat(obj, mat)
    return obj


def make_wall_along_pts(name, pts_2d, thickness, z_bottom, z_top, col, mat=None, closed=False):
    """Create a thick wall following a 2D polyline."""
    if len(pts_2d) < 2:
        return None
    bm = bmesh.new()
    segs = list(zip(pts_2d[:-1], pts_2d[1:]))
    if closed and (Vector(pts_2d[0]) - Vector(pts_2d[-1])).length > 1e-4:
        segs.append((pts_2d[-1], pts_2d[0]))

    h = z_top - z_bottom
    zc = (z_bottom + z_top) * 0.5
    for p1, p2 in segs:
        v1 = Vector((p1[0], p1[1], 0.0))
        v2 = Vector((p2[0], p2[1], 0.0))
        d = v2 - v1
        length = d.length
        if length < 0.05:
            continue
        ang = math.atan2(d.y, d.x)
        mid = (v1 + v2) * 0.5
        ret = bmesh.ops.create_cube(bm, size=1.0)
        verts = ret["verts"]
        bmesh.ops.scale(bm, vec=(length, thickness, h), verts=verts)
        rot_m = Matrix.Rotation(ang, 3, "Z")
        bmesh.ops.rotate(bm, verts=verts, cent=(0, 0, 0), matrix=rot_m)
        bmesh.ops.translate(bm, verts=verts, vec=(mid.x, mid.y, zc))

    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    link_obj(obj, col)
    assign_mat(obj, mat)
    return obj
