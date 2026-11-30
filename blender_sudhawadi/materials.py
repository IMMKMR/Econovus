"""
Photorealistic Industrial PBR Material Library for Sudhawadi Industrial Warehouse.
Includes procedural roughness variation, brushed metals, painted machine enamels,
epoxy factory flooring, corrugated kraft board, and hazard striping.
Compatible with Blender 3.6 through 4.x (Cycles & EEVEE).
"""
import bpy


def _set_bsdf_input(bsdf, names, value):
    for name in names:
        if name in bsdf.inputs:
            bsdf.inputs[name].default_value = value
            return


def make_pbr(
    name,
    base_color=(0.5, 0.5, 0.5, 1.0),
    metallic=0.0,
    roughness=0.5,
    ior=1.45,
    alpha=1.0,
    transmission=0.0,
    coat=0.0,
    emission_color=None,
    emission_strength=0.0,
    noise_scale=0.0,
    noise_bump=0.0,
    roughness_var=0.0,
    color_var=0.0,
    wave_corrugation=0.0,
    wave_dir="X",
    hazard_stripes=False,
):
    if name in bpy.data.materials:
        return bpy.data.materials[name]

    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    out.location = (650, 0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (260, 0)

    bsdf.inputs["Base Color"].default_value = base_color
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    _set_bsdf_input(bsdf, ("IOR",), ior)
    _set_bsdf_input(bsdf, ("Alpha",), alpha)
    _set_bsdf_input(bsdf, ("Transmission Weight", "Transmission"), transmission)
    if coat > 0.0:
        _set_bsdf_input(bsdf, ("Coat Weight", "Clearcoat"), coat)
        _set_bsdf_input(bsdf, ("Coat Roughness", "Clearcoat Roughness"), 0.12)

    if emission_color and emission_strength > 0.0:
        _set_bsdf_input(bsdf, ("Emission Color", "Emission"), emission_color)
        _set_bsdf_input(bsdf, ("Emission Strength",), emission_strength)

    tex_coord = None
    if noise_scale > 0.0 or wave_corrugation > 0.0 or hazard_stripes:
        tex_coord = nt.nodes.new("ShaderNodeTexCoord")
        tex_coord.location = (-780, -100)

    if hazard_stripes:
        wave = nt.nodes.new("ShaderNodeTexWave")
        wave.location = (-460, 120)
        wave.wave_type = "BANDS"
        wave.bands_direction = "DIAGONAL"
        wave.wave_profile = "SAW"
        wave.inputs["Scale"].default_value = 3.5
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.location = (-180, 120)
        ramp.color_ramp.interpolation = "CONSTANT"
        ramp.color_ramp.elements[0].position = 0.0
        ramp.color_ramp.elements[0].color = (0.04, 0.04, 0.04, 1.0)
        ramp.color_ramp.elements[1].position = 0.48
        ramp.color_ramp.elements[1].color = (0.94, 0.72, 0.04, 1.0)
        nt.links.new(tex_coord.outputs["Object"], wave.inputs["Vector"])
        nt.links.new(wave.outputs["Fac"], ramp.inputs["Fac"])
        nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])

    if noise_scale > 0.0:
        noise = nt.nodes.new("ShaderNodeTexNoise")
        noise.location = (-480, -160)
        noise.inputs["Scale"].default_value = noise_scale
        noise.inputs["Detail"].default_value = 7.0
        noise.inputs["Roughness"].default_value = 0.62
        nt.links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])

        if noise_bump > 0.0:
            bump = nt.nodes.new("ShaderNodeBump")
            bump.location = (-80, -240)
            bump.inputs["Strength"].default_value = noise_bump
            bump.inputs["Distance"].default_value = 0.02
            nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
            nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

        if roughness_var > 0.0:
            mr = nt.nodes.new("ShaderNodeMapRange")
            mr.location = (-120, -60)
            mr.inputs["From Min"].default_value = 0.25
            mr.inputs["From Max"].default_value = 0.75
            mr.inputs["To Min"].default_value = max(0.04, roughness - roughness_var)
            mr.inputs["To Max"].default_value = min(0.98, roughness + roughness_var)
            nt.links.new(noise.outputs["Fac"], mr.inputs["Value"])
            nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])

        if color_var > 0.0 and not hazard_stripes:
            ramp = nt.nodes.new("ShaderNodeValToRGB")
            ramp.location = (-140, 140)
            c0 = tuple(max(0.0, base_color[i] * (1.0 - color_var)) for i in range(3)) + (1.0,)
            c1 = tuple(min(1.0, base_color[i] * (1.0 + color_var)) for i in range(3)) + (1.0,)
            ramp.color_ramp.elements[0].position = 0.25
            ramp.color_ramp.elements[0].color = c0
            ramp.color_ramp.elements[1].position = 0.75
            ramp.color_ramp.elements[1].color = c1
            nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
            nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])

    elif wave_corrugation > 0.0:
        wave = nt.nodes.new("ShaderNodeTexWave")
        wave.location = (-460, -180)
        wave.wave_type = "BANDS"
        wave.bands_direction = wave_dir
        wave.wave_profile = "SIN"
        wave.inputs["Scale"].default_value = wave_corrugation
        wave.inputs["Distortion"].default_value = 0.0
        bump = nt.nodes.new("ShaderNodeBump")
        bump.location = (-100, -180)
        bump.inputs["Strength"].default_value = 0.45
        bump.inputs["Distance"].default_value = 0.03
        nt.links.new(tex_coord.outputs["Object"], wave.inputs["Vector"])
        nt.links.new(wave.outputs["Fac"], bump.inputs["Height"])
        nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def build_material_library():
    """Create and return a dict of all photorealistic industrial PBR materials."""
    return {
        # --- Architectural & Site ---
        "concrete_floor": make_pbr(
            "Mat_Concrete_Floor", (0.34, 0.36, 0.38, 1.0), metallic=0.0, roughness=0.34,
            coat=0.25, noise_scale=0.35, noise_bump=0.03, roughness_var=0.14, color_var=0.10
        ),
        "concrete_plinth": make_pbr(
            "Mat_Concrete_Plinth", (0.18, 0.19, 0.20, 1.0), metallic=0.0, roughness=0.78,
            noise_scale=8.0, noise_bump=0.14, color_var=0.10
        ),
        "concrete_wall": make_pbr(
            "Mat_Concrete_Wall", (0.70, 0.71, 0.72, 1.0), metallic=0.0, roughness=0.68,
            noise_scale=6.0, noise_bump=0.07, color_var=0.06
        ),
        "asphalt": make_pbr(
            "Mat_Asphalt_Road", (0.14, 0.145, 0.15, 1.0), metallic=0.0, roughness=0.78,
            noise_scale=28.0, noise_bump=0.14, roughness_var=0.10, color_var=0.08
        ),
        "road_white": make_pbr(
            "Mat_Road_White_Paint", (0.92, 0.93, 0.94, 1.0), metallic=0.0, roughness=0.52
        ),
        "curb_yellow": make_pbr(
            "Mat_Curb_Yellow", (0.90, 0.72, 0.08, 1.0), metallic=0.0, roughness=0.58
        ),
        "soil_bed": make_pbr(
            "Mat_Garden_Soil", (0.16, 0.14, 0.11, 1.0), metallic=0.0, roughness=0.95,
            noise_scale=22.0, noise_bump=0.24, color_var=0.15
        ),
        "foliage_light": make_pbr(
            "Mat_Tree_Foliage_Light", (0.19, 0.38, 0.10, 1.0), metallic=0.0, roughness=0.78,
            noise_scale=18.0, noise_bump=0.20, color_var=0.18
        ),
        "truck_white": make_pbr(
            "Mat_Truck_White", (0.88, 0.89, 0.90, 1.0), metallic=0.15, roughness=0.26, coat=0.45
        ),
        "beacon_green": make_pbr(
            "Mat_Beacon_Green", (0.08, 0.85, 0.24, 1.0), metallic=0.0, roughness=0.15,
            emission_color=(0.10, 0.95, 0.30, 1.0), emission_strength=4.5
        ),
        "beacon_amber": make_pbr(
            "Mat_Beacon_Amber", (0.95, 0.62, 0.05, 1.0), metallic=0.0, roughness=0.15,
            emission_color=(1.0, 0.68, 0.08, 1.0), emission_strength=3.5
        ),
        "paver": make_pbr(
            "Mat_Paver_Apron", (0.42, 0.41, 0.39, 1.0), metallic=0.0, roughness=0.80,
            noise_scale=25.0, noise_bump=0.14, color_var=0.08
        ),
        "steel_frame": make_pbr(
            "Mat_Steel_Structure", (0.13, 0.21, 0.29, 1.0), metallic=0.72, roughness=0.36,
            noise_scale=12.0, noise_bump=0.03, roughness_var=0.06
        ),
        "steel_galv": make_pbr(
            "Mat_Steel_Galvanized", (0.60, 0.63, 0.66, 1.0), metallic=0.90, roughness=0.28,
            noise_scale=18.0, noise_bump=0.03, roughness_var=0.08
        ),
        "cladding": make_pbr(
            "Mat_Corrugated_Cladding", (0.36, 0.39, 0.43, 1.0), metallic=0.78, roughness=0.34,
            wave_corrugation=8.0
        ),
        "roof_sheet": make_pbr(
            "Mat_Roof_Sheet", (0.64, 0.67, 0.70, 1.0), metallic=0.80, roughness=0.32,
            wave_corrugation=7.0
        ),
        "skylight": make_pbr(
            "Mat_Skylight_Poly", (0.76, 0.90, 0.98, 1.0), metallic=0.0, roughness=0.22,
            transmission=0.68, alpha=0.82, emission_color=(0.82, 0.92, 1.0, 1.0), emission_strength=0.45
        ),
        "curtain_glass": make_pbr(
            "Mat_Curtain_Glass", (0.14, 0.38, 0.44, 1.0), metallic=0.14, roughness=0.05,
            ior=1.52, transmission=0.80, alpha=0.52
        ),
        "orange_accent": make_pbr(
            "Mat_Orange_Accent", (0.82, 0.30, 0.06, 1.0), metallic=0.22, roughness=0.30, coat=0.35
        ),
        "shutter_steel": make_pbr(
            "Mat_Shutter_Steel", (0.48, 0.49, 0.51, 1.0), metallic=0.72, roughness=0.38,
            wave_corrugation=14.0
        ),
        "door_painted": make_pbr(
            "Mat_Door_Painted", (0.16, 0.23, 0.30, 1.0), metallic=0.32, roughness=0.36, coat=0.20
        ),

        # --- Industrial Machinery Enamels & Metals ---
        "machinery_steel": make_pbr(
            "Mat_Machinery_Steel", (0.46, 0.49, 0.53, 1.0), metallic=0.88, roughness=0.26,
            noise_scale=22.0, noise_bump=0.02, roughness_var=0.06
        ),
        "stainless_steel": make_pbr(
            "Mat_Stainless_304", (0.78, 0.80, 0.82, 1.0), metallic=0.96, roughness=0.20,
            noise_scale=30.0, noise_bump=0.015, roughness_var=0.05
        ),
        "conveyor_roller": make_pbr(
            "Mat_Conveyor_Roller", (0.72, 0.74, 0.76, 1.0), metallic=0.94, roughness=0.22
        ),
        "bhs_white": make_pbr(
            "Mat_BHS_Enamel_White", (0.82, 0.84, 0.85, 1.0), metallic=0.15, roughness=0.28,
            coat=0.45, noise_scale=10.0, roughness_var=0.05
        ),
        "bhs_blue": make_pbr(
            "Mat_BHS_Corporate_Blue", (0.04, 0.22, 0.48, 1.0), metallic=0.25, roughness=0.26,
            coat=0.50, noise_scale=12.0, roughness_var=0.05
        ),
        "machinery_blue": make_pbr(
            "Mat_Machinery_Blue", (0.06, 0.25, 0.48, 1.0), metallic=0.30, roughness=0.30,
            coat=0.40, noise_scale=14.0, roughness_var=0.06
        ),
        "machinery_green": make_pbr(
            "Mat_Machinery_Green", (0.06, 0.34, 0.18, 1.0), metallic=0.25, roughness=0.32,
            coat=0.35, noise_scale=14.0, roughness_var=0.06
        ),
        "machinery_yellow": make_pbr(
            "Mat_Machinery_Yellow", (0.88, 0.64, 0.05, 1.0), metallic=0.18, roughness=0.30,
            coat=0.35
        ),
        "thermax_red": make_pbr(
            "Mat_Thermax_Red", (0.68, 0.10, 0.08, 1.0), metallic=0.25, roughness=0.32,
            coat=0.40
        ),
        "boiler_cladding": make_pbr(
            "Mat_Boiler_Aluminum_Cladding", (0.70, 0.72, 0.74, 1.0), metallic=0.92, roughness=0.24,
            noise_scale=20.0, noise_bump=0.02, roughness_var=0.06
        ),
        "cast_iron": make_pbr(
            "Mat_Cast_Iron_Dark", (0.10, 0.11, 0.12, 1.0), metallic=0.78, roughness=0.52,
            noise_scale=35.0, noise_bump=0.08
        ),
        "steam_insulation": make_pbr(
            "Mat_Steam_Pipe_Insulation", (0.76, 0.78, 0.80, 1.0), metallic=0.82, roughness=0.30
        ),
        "saifan_white": make_pbr(
            "Mat_Saifan_White", (0.85, 0.86, 0.84, 1.0), metallic=0.12, roughness=0.28, coat=0.40
        ),
        "saifan_teal": make_pbr(
            "Mat_Saifan_Teal", (0.05, 0.38, 0.42, 1.0), metallic=0.25, roughness=0.30, coat=0.40
        ),
        "brass_roller": make_pbr(
            "Mat_Brass_Roller", (0.78, 0.58, 0.22, 1.0), metallic=0.95, roughness=0.18
        ),
        "control_panel": make_pbr(
            "Mat_Control_Panel", (0.18, 0.20, 0.22, 1.0), metallic=0.38, roughness=0.38, coat=0.20
        ),
        "hmi_screen": make_pbr(
            "Mat_HMI_Display", (0.06, 0.18, 0.28, 1.0), metallic=0.0, roughness=0.08,
            emission_color=(0.14, 0.62, 0.88, 1.0), emission_strength=2.2
        ),
        "canvas_belt": make_pbr(
            "Mat_Canvas_Belt", (0.32, 0.27, 0.20, 1.0), metallic=0.0, roughness=0.88,
            noise_scale=45.0, noise_bump=0.12
        ),
        "dark_rubber": make_pbr(
            "Mat_Dark_Rubber", (0.05, 0.05, 0.055, 1.0), metallic=0.0, roughness=0.72,
            noise_scale=40.0, noise_bump=0.06
        ),
        "econovus_green": make_pbr(
            "Mat_Econovus_Brand_Green", (0.03, 0.28, 0.09, 1.0), metallic=0.10, roughness=0.32, coat=0.30
        ),

        # --- Packaging & Natural Materials ---
        "kraft_paper": make_pbr(
            "Mat_Kraft_Paper", (0.56, 0.39, 0.21, 1.0), metallic=0.0, roughness=0.84,
            noise_scale=28.0, noise_bump=0.09, color_var=0.12
        ),
        "timber_pallet": make_pbr(
            "Mat_Timber_Pallet", (0.64, 0.47, 0.26, 1.0), metallic=0.0, roughness=0.76,
            noise_scale=18.0, noise_bump=0.11, color_var=0.14
        ),
        "river_water": make_pbr(
            "Mat_Water_Sudha_River", (0.05, 0.16, 0.15, 1.0), metallic=0.0, roughness=0.08,
            ior=1.333, transmission=0.45, noise_scale=6.0, noise_bump=0.07
        ),
        "grass": make_pbr(
            "Mat_Grass_GreenBelt", (0.14, 0.30, 0.09, 1.0), metallic=0.0, roughness=0.92,
            noise_scale=14.0, noise_bump=0.20, color_var=0.15
        ),
        "terrain": make_pbr(
            "Mat_Terrain_Soil", (0.28, 0.24, 0.18, 1.0), metallic=0.0, roughness=0.94,
            noise_scale=10.0, noise_bump=0.22
        ),
        "foliage": make_pbr(
            "Mat_Tree_Foliage", (0.11, 0.26, 0.08, 1.0), metallic=0.0, roughness=0.85,
            noise_scale=16.0, noise_bump=0.18, color_var=0.16
        ),
        "bark": make_pbr(
            "Mat_Tree_Bark", (0.22, 0.15, 0.10, 1.0), metallic=0.0, roughness=0.90,
            noise_scale=24.0, noise_bump=0.25
        ),

        # --- Safety Markings & Lighting ---
        "safety_yellow": make_pbr(
            "Mat_Safety_Yellow_Line", (0.94, 0.72, 0.04, 1.0), metallic=0.0, roughness=0.42
        ),
        "safety_blue": make_pbr(
            "Mat_Pedestrian_Blue_Line", (0.08, 0.36, 0.78, 1.0), metallic=0.0, roughness=0.42
        ),
        "safety_hazard": make_pbr(
            "Mat_Safety_Hazard_Stripes", (0.94, 0.72, 0.04, 1.0), metallic=0.0, roughness=0.45,
            hazard_stripes=True
        ),
        "led_highbay": make_pbr(
            "Mat_LED_HighBay", (1.0, 0.98, 0.95, 1.0), metallic=0.0, roughness=0.18,
            emission_color=(1.0, 0.97, 0.92, 1.0), emission_strength=16.0
        ),
    }
