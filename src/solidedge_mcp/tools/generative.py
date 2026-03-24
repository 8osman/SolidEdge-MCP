"""Generative design tools for Solid Edge MCP."""

from solidedge_mcp.managers import generative_manager

# === Study Management ===


def create_generative_study(name: str = "Study1") -> dict:
    """Create a new generative design study in the active document.

    Generative design studies may require GUI bootstrap (first study
    created manually) in some Solid Edge versions.
    """
    return generative_manager.create_study(name)


def list_generative_studies() -> dict:
    """List all generative design studies in the active document."""
    return generative_manager.list_studies()


def get_generative_study_info(study_index: int = 0) -> dict:
    """Query properties of a generative design study (optimization type, status, etc.).

    study_index: 0-based index of the study.
    """
    return generative_manager.get_study_info(study_index)


def delete_generative_study(study_index: int = 0) -> dict:
    """Delete a generative design study.

    study_index: 0-based index of the study.
    """
    return generative_manager.delete_study(study_index)


# === Load Cases & Loads ===


def add_generative_load_case(study_index: int = 0, name: str = "LoadCase1") -> dict:
    """Add a load case to a generative design study.

    study_index: 0-based index of the study.
    name: Name for the load case.
    """
    return generative_manager.add_load_case(study_index, name)


def add_generative_load(
    study_index: int = 0,
    load_case_index: int = 0,
    load_type: str = "force",
    magnitude: float = 100.0,
    direction_x: float = 0.0,
    direction_y: float = 0.0,
    direction_z: float = -1.0,
    face_index: int = 0,
) -> dict:
    """Add a force, pressure, or torque load to a load case.

    study_index: 0-based index of the study.
    load_case_index: 0-based index of the load case within the study.
    load_type: 'force', 'pressure', or 'torque'.
    magnitude: Load magnitude (N for force, Pa for pressure, N*m for torque).
    direction_x/y/z: Direction vector components.
    face_index: 0-based index of the face to apply the load to.
    """
    return generative_manager.add_load(
        study_index,
        load_case_index,
        load_type,
        magnitude,
        direction_x,
        direction_y,
        direction_z,
        face_index,
    )


# === Constraints ===


def add_generative_constraint(
    study_index: int = 0,
    constraint_type: str = "fixed",
    face_index: int = 0,
    displacement_x: float = 0.0,
    displacement_y: float = 0.0,
    displacement_z: float = 0.0,
) -> dict:
    """Add a constraint (fixed/pinned/displacement) to a generative study.

    study_index: 0-based index of the study.
    constraint_type: 'fixed', 'pinned', 'displacement', or 'max_displacement'.
    face_index: 0-based index of the face to constrain.
    displacement_x/y/z: Displacement values in meters (only for displacement types).
    """
    return generative_manager.add_constraint(
        study_index,
        constraint_type,
        face_index,
        displacement_x,
        displacement_y,
        displacement_z,
    )


# === Preserve Regions ===


def add_generative_preserve_region(study_index: int = 0, face_index: int = 0) -> dict:
    """Add a preserve (keep-out) region to a generative study.

    Preserve regions mark geometry that must not be modified during
    topology optimization.

    study_index: 0-based index of the study.
    face_index: 0-based index of the face to preserve.
    """
    return generative_manager.add_preserve_region(study_index, face_index)


# === Global Settings ===


def set_generative_gravity(
    study_index: int = 0,
    enabled: bool = True,
    magnitude: float = 9.80665,
    direction_x: float = 0.0,
    direction_y: float = 0.0,
    direction_z: float = -1.0,
) -> dict:
    """Set global gravity load for a generative study.

    study_index: 0-based index of the study.
    enabled: Whether gravity is enabled.
    magnitude: Gravity in m/s^2 (default: 9.80665).
    direction_x/y/z: Gravity direction vector components.
    """
    return generative_manager.set_gravity(
        study_index,
        enabled,
        magnitude,
        direction_x,
        direction_y,
        direction_z,
    )


def set_generative_symmetry(
    study_index: int = 0,
    symmetry_type: str = "half",
    plane_index: int = 1,
) -> dict:
    """Set planar symmetry for a generative study.

    study_index: 0-based index of the study.
    symmetry_type: 'half', 'quarter', or 'one_eighth'.
    plane_index: 1-based reference plane index for the symmetry plane.
    """
    return generative_manager.set_symmetry(study_index, symmetry_type, plane_index)


# === Manufacturing Constraints ===


def set_generative_manufacturing(
    study_index: int = 0,
    extrusion_axis: str = "none",
    extrusion_direction: str = "both",
    overhang_draft_angle: float = 0.0,
    overhang_draft_direction: str = "none",
) -> dict:
    """Set manufacturing constraints for a generative study.

    Controls extrusion axis (for castability), overhang draft angle
    (for additive manufacturing), and related direction settings.

    study_index: 0-based index of the study.
    extrusion_axis: 'none', 'x', 'y', or 'z'.
    extrusion_direction: 'positive', 'negative', or 'both'.
    overhang_draft_angle: Draft angle in degrees (0 = no constraint).
    overhang_draft_direction: 'none', 'x', 'y', or 'z'.
    """
    return generative_manager.set_manufacturing(
        study_index,
        extrusion_axis,
        extrusion_direction,
        overhang_draft_angle,
        overhang_draft_direction,
    )


# === Optimization Target ===


def set_generative_optimization_target(
    study_index: int = 0,
    optimization_type: str = "reduce_mass",
    value: float = 50.0,
) -> dict:
    """Set the optimization target for a generative study.

    study_index: 0-based index of the study.
    optimization_type: 'reduce_mass' (percentage) or 'factor_of_safety'.
    value: For 'reduce_mass': percentage 0-100. For 'factor_of_safety': target FOS.
    """
    return generative_manager.set_optimization_target(
        study_index,
        optimization_type,
        value,
    )


# === Solve & Results ===


def solve_generative_study(study_index: int = 0) -> dict:
    """Run the generative design solver.

    study_index: 0-based index of the study. May take significant time.
    """
    return generative_manager.solve_study(study_index)


def get_generative_results(study_index: int = 0) -> dict:
    """Query results after solving a generative study.

    Returns mass reduction, factor of safety, stress, displacement, etc.

    study_index: 0-based index of the study.
    """
    return generative_manager.get_results(study_index)


# === Material ===


def set_generative_material(study_index: int = 0, material_name: str = "Steel") -> dict:
    """Set the material for a generative design study.

    study_index: 0-based index of the study.
    material_name: Material name from the Solid Edge library (e.g. 'Steel', 'Aluminum').
    """
    return generative_manager.set_material(study_index, material_name)


# === Registration ===


def register(mcp):
    """Register generative design tools with the MCP server."""
    # Study management
    mcp.tool()(create_generative_study)
    mcp.tool()(list_generative_studies)
    mcp.tool()(get_generative_study_info)
    mcp.tool()(delete_generative_study)
    # Load cases & loads
    mcp.tool()(add_generative_load_case)
    mcp.tool()(add_generative_load)
    # Constraints
    mcp.tool()(add_generative_constraint)
    # Preserve regions
    mcp.tool()(add_generative_preserve_region)
    # Global settings
    mcp.tool()(set_generative_gravity)
    mcp.tool()(set_generative_symmetry)
    # Manufacturing constraints
    mcp.tool()(set_generative_manufacturing)
    # Optimization target
    mcp.tool()(set_generative_optimization_target)
    # Solve & results
    mcp.tool()(solve_generative_study)
    mcp.tool()(get_generative_results)
    # Material
    mcp.tool()(set_generative_material)
