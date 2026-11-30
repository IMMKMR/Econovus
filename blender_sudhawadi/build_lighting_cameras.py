"""
Environment, Indian Daylight Lighting, Interior High-Bay Lights,
10 Required Architectural Cameras, and 2.5-Minute Walkthrough Path.
"""
import math
import bpy
from mathutils import Vector
from mesh_utils import get_collection, link_obj, make_box


def _aim_camera(cam_obj, location, target):
    cam_obj.location = Vector(location)
    direction = Vector(target) - Vector(location)
    rot_quat = direction.to_track_quat("-Z", "Y")
    cam_obj.rotation_euler = rot_quat.to_euler()


def _create_camera(name, location, target, lens_mm, col, dof_dist=None):
    cam_data = bpy.data.cameras.new(name=name)
    cam_data.lens = lens_mm
    cam_data.clip_start = 0.2
    cam_data.clip_end = 2000.0
    if dof_dist:
        cam_data.dof.use_dof = True
        cam_data.dof.focus_distance = dof_dist
        cam_data.dof.aperture_fstop = 5.6
    cam_obj = bpy.data.objects.new(name, cam_data)
    link_obj(cam_obj, col)
    _aim_camera(cam_obj, location, target)
    return cam_obj


def _add_area_light(name, location, size_x, size_y, energy, color, col):
    ldata = bpy.data.lights.new(name=name, type="AREA")
    ldata.shape = "RECTANGLE"
    ldata.size = size_x
    ldata.size_y = size_y
    ldata.energy = energy
    ldata.color = color
    lobj = bpy.data.objects.new(name, ldata)
    lobj.location = location
    link_obj(lobj, col)
    return lobj


def build_lighting_and_cameras(mats):
    col = get_collection("09_Lighting_Cameras")

    # 1. World Sky (Nishita Physical Sky for Maharashtra, India daylight)
    scene = bpy.context.scene
    if scene.world is None:
        scene.world = bpy.data.worlds.new("Sudhawadi_Sky")
    world = scene.world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = 0.42
    sky = nt.nodes.new("ShaderNodeTexSky")
    sky.sky_type = "NISHITA"
    sky.sun_disc = False
    sky.sun_elevation = math.radians(42.0)
    sky.sun_rotation = math.radians(135.0)
    sky.air_density = 1.15
    sky.dust_density = 0.90
    nt.links.new(sky.outputs["Color"], bg.inputs["Color"])
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # Key Sun Lamp for crisp architectural shadows
    sun_data = bpy.data.lights.new("Sun_India_Daylight", type="SUN")
    sun_data.energy = 2.4
    sun_data.angle = math.radians(0.8)
    sun_data.color = (1.0, 0.95, 0.88)
    sun_obj = bpy.data.objects.new("Sun_India_Daylight", sun_data)
    sun_obj.location = (60.0, -40.0, 120.0)
    sun_obj.rotation_euler = (math.radians(48.0), math.radians(15.0), math.radians(-35.0))
    link_obj(sun_obj, col)

    # 2. Interior Industrial High-Bay LED Lights (Shed 1, Shed 2, Shed 3)
    for x in range(16, 130, 20):
        for y in (14.0, 34.0, 52.0):
            _add_area_light(f"LED_Shed1_{x}_{int(y)}", (float(x), y, 11.4), 2.2, 1.0, 3200.0, (0.96, 0.98, 1.0), col)
            make_box(f"HighBay_Fixture_S1_{x}_{int(y)}", (float(x), y, 11.55), (1.4, 0.7, 0.12), col, mats["led_highbay"])

    for x in range(16, 130, 24):
        _add_area_light(f"LED_Shed2_{x}", (float(x), -7.5, 8.8), 1.8, 0.9, 2600.0, (0.98, 0.97, 0.94), col)
        make_box(f"HighBay_Fixture_S2_{x}", (float(x), -7.5, 8.95), (1.2, 0.6, 0.10), col, mats["led_highbay"])
        _add_area_light(f"LED_Shed3_{x}", (float(x), -40.0, 11.6), 2.0, 0.9, 3000.0, (0.96, 0.98, 1.0), col)
        make_box(f"HighBay_Fixture_S3_{x}", (float(x), -40.0, 11.75), (1.3, 0.65, 0.10), col, mats["led_highbay"])

    # Warm accent fill in Boiler & Glue Kitchen bay for crisp metallic highlights
    _add_area_light("Accent_Boiler_Bay", (22.0, -9.5, 7.2), 4.0, 2.0, 1800.0, (1.0, 0.92, 0.82), col)
    _add_area_light("Accent_GlueKitchen_Bay", (39.4, -9.5, 7.2), 4.0, 2.0, 1800.0, (0.94, 0.98, 1.0), col)

    # Office G+1 warm interior lighting
    for floor_z in (4.2, 8.2):
        _add_area_light(f"Office_Light_{int(floor_z)}", (24.7, -62.7, floor_z), 10.0, 6.0, 1200.0, (1.0, 0.93, 0.84), col)

    # 3. All 10 Required Camera Views
    c1 = _create_camera("Cam_01_Aerial_Overview", (-120.0, -165.0, 155.0), (58.0, -5.0, 6.0), 32.0, col)
    _create_camera("Cam_02_Isometric_Four_Sheds", (-95.0, -130.0, 95.0), (55.0, -10.0, 5.0), 40.0, col)
    _create_camera("Cam_03_Front_Elevation", (-90.0, 0.0, 12.0), (40.0, 0.0, 8.0), 35.0, col)
    _create_camera("Cam_04_Side_Elevation_S1_S2", (-75.0, 25.0, 8.0), (68.0, 25.0, 8.0), 35.0, col)
    _create_camera("Cam_05_Low_Angle_Showcase", (-6.0, -88.0, 2.2), (24.7, -62.7, 5.5), 26.0, col)
    _create_camera("Cam_06_Main_Entrance_Approach", (-92.0, 20.5, 4.2), (0.0, 20.5, 6.2), 28.0, col)
    _create_camera("Cam_07_Shed1_Interior_Wide", (14.0, 20.0, 4.5), (95.0, 32.0, 3.0), 21.0, col)
    _create_camera("Cam_08_BHS_Machinery_Closeup", (32.0, 16.5, 3.2), (62.0, 10.4, 2.2), 35.0, col, dof_dist=18.0)
    _create_camera("Cam_09_Shed2_Reels_Storage", (42.0, -12.5, 4.2), (82.0, -6.5, 2.5), 24.0, col)
    _create_camera("Cam_10_Complete_Site_Aerial", (70.0, -180.0, 210.0), (65.0, -5.0, 0.0), 28.0, col)
    # Dedicated Machine Showcase Cameras for Upgraded Realistic Equipment
    _create_camera("Cam_11_Boiler_GlueKitchen", (12.5, -12.5, 4.2), (31.0, -6.1, 2.6), 24.0, col)
    _create_camera("Cam_12_NEPTEK_Flexo_Zone", (62.0, 42.0, 4.6), (92.0, 53.0, 2.2), 24.0, col)
    _create_camera("Cam_13_Shed3_Saifan_Line", (72.0, -40.5, 3.8), (104.0, -49.5, 2.0), 26.0, col)

    # Set Cam_Walkthrough_Film as default active camera for immediate playback
    # 4. 2.5-Minute Corporate Brand Film (3600 frames @ 24 fps)
    scene.frame_start = 1
    scene.frame_end = 3600
    scene.render.fps = 24

    # Storyboard keyframes: (frame, cam_pos, target_pos, lens_mm, fstop, cut_from_prev)
    storyboard = [
        # Act 1: Grand Aerial Reveal & Clean Entrance Driveway Approach (0:00 - 0:20)
        (1,    (175.0, -145.0, 115.0), (50.0,   0.0,  6.0), 24.0, 8.0, False),
        (240,  (-95.0, -110.0,  65.0), (35.0, -10.0,  6.0), 26.0, 8.0, False),
        (241,  (-92.0,   20.5,   4.2), ( 0.0,  20.5,  5.5), 28.0, 5.6, True),
        (480,  (-30.0,   20.5,   4.0), ( 5.0,  18.5,  4.2), 28.0, 5.6, False),
        # Act 2: Clean Cut to Office G+1 Curtain Wall & Shed 1 Open Shutter Approach (0:20 - 0:35)
        (481,  (-12.0,  -88.0,   3.2), (24.7, -62.7,  5.5), 32.0, 4.0, True),
        (720,  (  4.0,  -84.0,   3.8), (24.7, -62.7,  5.2), 30.0, 4.5, False),
        (721,  (-12.0,   17.5,   3.4), (35.0,  17.5,  3.2), 26.0, 5.6, True),
        (840,  (  8.0,   17.8,   3.2), (55.0,  15.0,  2.5), 24.0, 4.5, False),
        # Act 3: Shed 1 Interior - BHS 2500 Wet End -> Dry End -> YSF-D Flexo & NEPTEK Conveyors (0:35 - 1:25)
        (1320, ( 48.0,   18.4,   3.0), (66.0,  10.4,  2.4), 30.0, 3.5, False),
        (1680, (105.5,   14.2,   3.4), (122.0, 10.4,  2.2), 28.0, 4.0, False),
        (1681, ( 64.0,   42.5,   4.4), (88.0,  54.5,  2.0), 24.0, 4.5, True),
        (2040, ( 96.0,   40.0,   4.2), (110.0, 46.5,  1.8), 26.0, 4.5, False),
        # Act 4: Clean Cut to Shed 2 (Thermax Boiler, Glue Kitchen & 936T Reels) & Shed 3 (Saifan Line) (1:25 - 2:00)
        (2041, ( 12.2,  -12.4,   3.8), (24.0,  -6.1,  2.6), 24.0, 4.0, True),
        (2320, ( 31.5,  -12.5,   3.9), (42.0,  -6.1,  2.8), 24.0, 4.0, False),
        (2520, ( 48.0,  -12.2,   5.2), (82.0,  -6.5,  2.8), 24.0, 4.5, False),
        (2521, ( 70.0,  -41.5,   3.6), (98.0, -49.5,  2.0), 26.0, 5.0, True),
        (2880, ( 96.0,  -42.0,   3.4), (112.0,-49.5,  2.0), 26.0, 5.0, False),
        # Act 5: Clean Cut to Hero Aerial Pull-Back Finale (2:00 - 2:30)
        (2881, (145.0,  -65.0,  22.0), (45.0, -10.0,  5.0), 26.0, 8.0, True),
        (3240, (155.0, -125.0,  75.0), (45.0,  -5.0,  4.0), 24.0, 8.0, False),
        (3600, (-110.0,-165.0, 145.0), (55.0,  -5.0,  4.0), 24.0, 8.0, False),
    ]

    target_empty = bpy.data.objects.new("Walkthrough_Target", None)
    target_empty.empty_display_type = "PLAIN_AXES"
    target_empty.location = storyboard[0][2]
    link_obj(target_empty, col)

    walk_cam = _create_camera("Cam_Walkthrough_Film", storyboard[0][1], storyboard[0][2], 24.0, col)
    walk_cam.data.dof.use_dof = True
    walk_cam.data.dof.focus_object = target_empty

    c_track = walk_cam.constraints.new("TRACK_TO")
    c_track.target = target_empty
    c_track.track_axis = "TRACK_NEGATIVE_Z"
    c_track.up_axis = "UP_Y"

    cut_prev_frames = set()
    for frame, cpos, tpos, lens, fstop, is_cut in storyboard:
        if is_cut:
            cut_prev_frames.add(frame - 1)
        scene.frame_set(frame)
        walk_cam.location = Vector(cpos)
        walk_cam.keyframe_insert(data_path="location", frame=frame)
        target_empty.location = Vector(tpos)
        target_empty.keyframe_insert(data_path="location", frame=frame)
        walk_cam.data.lens = lens
        walk_cam.data.keyframe_insert(data_path="lens", frame=frame)
        walk_cam.data.dof.aperture_fstop = fstop
        walk_cam.data.dof.keyframe_insert(data_path="aperture_fstop", frame=frame)

    # Smooth Bezier easing, with CONSTANT interpolation on cut frames so camera never clips walls
    for obj_anim in (walk_cam, target_empty, walk_cam.data):
        if obj_anim.animation_data and obj_anim.animation_data.action:
            for fc in obj_anim.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    if int(round(kp.co[0])) in cut_prev_frames:
                        kp.interpolation = "CONSTANT"
                    else:
                        kp.interpolation = "BEZIER"
                        kp.handle_left_type = "AUTO_CLAMPED"
                        kp.handle_right_type = "AUTO_CLAMPED"

    scene.frame_set(1)
    scene.camera = walk_cam
