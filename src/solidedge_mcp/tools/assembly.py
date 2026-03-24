from solidedge_mcp.managers import assembly_manager


def assembly_add_component(file_path: str, x: float = 0, y: float = 0, z: float = 0) -> dict:
    """Add a component (part/assembly) to the active assembly at coordinates."""
    return assembly_manager.add_component(file_path, x, y, z)


def assembly_list_components() -> dict:
    """List all components in the active assembly."""
    return assembly_manager.list_components()


def assembly_create_mate(mate_type: str, component1_index: int, component2_index: int) -> dict:
    """Create a mate relationship. Types: 'Mate', 'PlanarAlign', 'AxialAlign'."""
    # Note: Backend implementation might require specific args logic
    return assembly_manager.create_mate(mate_type, component1_index, component2_index)


def assembly_add_align(component1_index: int, component2_index: int) -> dict:
    """Add search-based align constraint (requires UI determination of faces)."""
    return assembly_manager.add_align_constraint(component1_index, component2_index)


def assembly_add_planar_align(component1_index: int, component2_index: int) -> dict:
    """Add search-based planar align constraint."""
    return assembly_manager.add_planar_align_constraint(component1_index, component2_index)


def assembly_add_axial_align(component1_index: int, component2_index: int) -> dict:
    """Add search-based axial align constraint."""
    return assembly_manager.add_axial_align_constraint(component1_index, component2_index)


def assembly_add_angle(component1_index: int, component2_index: int, angle: float) -> dict:
    """Add angle constraint."""
    return assembly_manager.add_angle_constraint(component1_index, component2_index, angle)


def assembly_get_component_info(component_index: int) -> dict:
    """Get detailed info about a component."""
    return assembly_manager.get_component_info(component_index)


def assembly_update_component_position(component_index: int, x: float, y: float, z: float) -> dict:
    """Update a component's position."""
    return assembly_manager.update_component_position(component_index, x, y, z)


def assembly_pattern_component(
    component_index: int, count: int, spacing: float, direction: str = "X"
) -> dict:
    """Create a linear pattern of a component."""
    return assembly_manager.pattern_component(component_index, count, spacing, direction)


def assembly_suppress_component(component_index: int, suppress: bool = True) -> dict:
    """Suppress or unsuppress a component."""
    return assembly_manager.suppress_component(component_index, suppress)


def assembly_get_bounding_box(component_index: int) -> dict:
    """Get the bounding box of a component."""
    return assembly_manager.get_occurrence_bounding_box(component_index)


def assembly_get_bom() -> dict:
    """Get a Bill of Materials for the assembly."""
    return assembly_manager.get_bom()


def assembly_get_relations() -> dict:
    """Get all assembly relations/constraints."""
    return assembly_manager.get_assembly_relations()


def assembly_get_tree() -> dict:
    """Get the hierarchical component tree."""
    return assembly_manager.get_document_tree()


def assembly_set_component_visibility(component_index: int, visible: bool) -> dict:
    """Set the visibility of a component."""
    return assembly_manager.set_component_visibility(component_index, visible)


def assembly_delete_component(component_index: int) -> dict:
    """Delete a component from the assembly."""
    return assembly_manager.delete_component(component_index)


def assembly_ground_component(component_index: int, ground: bool = True) -> dict:
    """Ground (fix) or unground a component."""
    return assembly_manager.ground_component(component_index, ground)


def assembly_check_interference(component_index: int | None = None) -> dict:
    """Run interference check."""
    return assembly_manager.check_interference(component_index)


def assembly_replace_component(component_index: int, new_file_path: str) -> dict:
    """Replace a component with another file."""
    return assembly_manager.replace_component(component_index, new_file_path)


def assembly_get_component_transform(component_index: int) -> dict:
    """Get the full transformation matrix of a component."""
    return assembly_manager.get_component_transform(component_index)


def assembly_get_structured_bom() -> dict:
    """Get a structured Bill of Materials (hierarchical)."""
    return assembly_manager.get_structured_bom()


def assembly_set_component_color(component_index: int, red: int, green: int, blue: int) -> dict:
    """Set the color of a component."""
    return assembly_manager.set_component_color(component_index, red, green, blue)


def assembly_occurrence_move(component_index: int, dx: float, dy: float, dz: float) -> dict:
    """Move a component by a relative delta."""
    return assembly_manager.occurrence_move(component_index, dx, dy, dz)


def assembly_occurrence_rotate(
    component_index: int,
    axis_x1: float,
    axis_y1: float,
    axis_z1: float,
    axis_x2: float,
    axis_y2: float,
    axis_z2: float,
    angle: float,
) -> dict:
    """Rotate a component around an axis (degrees)."""
    return assembly_manager.occurrence_rotate(
        component_index, axis_x1, axis_y1, axis_z1, axis_x2, axis_y2, axis_z2, angle
    )


def assembly_set_component_transform(
    component_index: int,
    origin_x: float,
    origin_y: float,
    origin_z: float,
    angle_x: float,
    angle_y: float,
    angle_z: float,
) -> dict:
    """Set a component's full transform (position + rotation). Angles in degrees."""
    return assembly_manager.set_component_transform(
        component_index, origin_x, origin_y, origin_z, angle_x, angle_y, angle_z
    )


def assembly_set_component_origin(component_index: int, x: float, y: float, z: float) -> dict:
    """Set a component's origin (position only)."""
    return assembly_manager.set_component_origin(component_index, x, y, z)


def assembly_mirror_component(component_index: int, plane_index: int) -> dict:
    """Mirror a component across a reference plane (1-based plane index)."""
    return assembly_manager.mirror_component(component_index, plane_index)


def assembly_get_occurrence_count() -> dict:
    """Get the count of top-level occurrences."""
    return assembly_manager.get_occurrence_count()


def assembly_is_subassembly(component_index: int) -> dict:
    """Check if a component is a subassembly (vs a part)."""
    return assembly_manager.is_subassembly(component_index)


def assembly_get_component_display_name(component_index: int) -> dict:
    """Get the display name of a component (user-visible label in assembly tree)."""
    return assembly_manager.get_component_display_name(component_index)


def assembly_get_occurrence_document(component_index: int) -> dict:
    """Get document info for a component's source file."""
    return assembly_manager.get_occurrence_document(component_index)


def assembly_get_sub_occurrences(component_index: int) -> dict:
    """Get sub-occurrences (children) of a component."""
    return assembly_manager.get_sub_occurrences(component_index)


def assembly_add_component_with_transform(
    file_path: str,
    origin_x: float = 0,
    origin_y: float = 0,
    origin_z: float = 0,
    angle_x: float = 0,
    angle_y: float = 0,
    angle_z: float = 0,
) -> dict:
    """Place a component with position and Euler rotation angles (degrees)."""
    return assembly_manager.add_component_with_transform(
        file_path, origin_x, origin_y, origin_z, angle_x, angle_y, angle_z
    )


def assembly_delete_relation(relation_index: int) -> dict:
    """Delete an assembly relation/constraint by 0-based index."""
    return assembly_manager.delete_relation(relation_index)


def assembly_get_relation_info(relation_index: int) -> dict:
    """Get detailed info about a specific assembly relation by 0-based index."""
    return assembly_manager.get_relation_info(relation_index)


def assembly_add_planar_relation(
    occurrence1_index: int,
    occurrence2_index: int,
    offset: float = 0.0,
    orientation: str = "Align",
) -> dict:
    """Add a planar relation between two components.

    orientation: 'Align', 'Antialign', 'NotSpecified'.
    """
    return assembly_manager.add_planar_relation(
        occurrence1_index, occurrence2_index, offset, orientation
    )


def assembly_add_axial_relation(
    occurrence1_index: int,
    occurrence2_index: int,
    orientation: str = "Align",
) -> dict:
    """Add an axial relation between two components.

    orientation: 'Align', 'Antialign', 'NotSpecified'.
    """
    return assembly_manager.add_axial_relation(occurrence1_index, occurrence2_index, orientation)


def assembly_add_angular_relation(
    occurrence1_index: int,
    occurrence2_index: int,
    angle: float = 0.0,
) -> dict:
    """Add an angular relation between two assembly components. Angle in degrees."""
    return assembly_manager.add_angular_relation(occurrence1_index, occurrence2_index, angle)


def assembly_add_point_relation(
    occurrence1_index: int,
    occurrence2_index: int,
) -> dict:
    """Add a point (connect) relation between two assembly components."""
    return assembly_manager.add_point_relation(occurrence1_index, occurrence2_index)


def assembly_add_tangent_relation(
    occurrence1_index: int,
    occurrence2_index: int,
) -> dict:
    """Add a tangent relation between two assembly components."""
    return assembly_manager.add_tangent_relation(occurrence1_index, occurrence2_index)


def assembly_add_gear_relation(
    occurrence1_index: int,
    occurrence2_index: int,
    ratio1: float = 1.0,
    ratio2: float = 1.0,
) -> dict:
    """Add a gear relation between two assembly components with gear ratios."""
    return assembly_manager.add_gear_relation(occurrence1_index, occurrence2_index, ratio1, ratio2)


def assembly_add_center_plane(
    occurrence1_index: int,
    occurrence2_index: int,
) -> dict:
    """Add a center plane constraint between two components.

    Creates a plane centered between two planar faces.
    """
    return assembly_manager.add_center_plane_constraint(occurrence1_index, occurrence2_index)


def assembly_add_axial_with_offset(
    occurrence1_index: int,
    occurrence2_index: int,
    offset: float = 0.0,
) -> dict:
    """Add an axial relation with parallel offset (for bolt/pin placement). Offset in meters."""
    return assembly_manager.add_axial_with_offset_constraint(
        occurrence1_index, occurrence2_index, offset
    )


def assembly_add_rigid_set(
    occurrence_indices: list[int],
) -> dict:
    """Lock multiple parts together as a rigid set. Provide list of 0-based occurrence indices."""
    return assembly_manager.add_rigid_set_constraint(occurrence_indices)


def assembly_add_barrel_cam(
    occurrence1_index: int,
    occurrence2_index: int,
) -> dict:
    """Add a barrel cam constraint (follower along cylindrical cam surface)."""
    return assembly_manager.add_barrel_cam_constraint(occurrence1_index, occurrence2_index)


def assembly_add_planar_cam(
    occurrence1_index: int,
    occurrence2_index: int,
) -> dict:
    """Add a planar cam constraint (follower along planar cam profile)."""
    return assembly_manager.add_planar_cam_constraint(occurrence1_index, occurrence2_index)


def assembly_add_path(
    occurrence1_index: int,
    occurrence2_index: int,
) -> dict:
    """Add a path constraint (movement along edge path of another component)."""
    return assembly_manager.add_path_constraint(occurrence1_index, occurrence2_index)


def assembly_add_point_inferred(
    occurrence1_index: int,
    occurrence2_index: int,
) -> dict:
    """Add a simplified point connection with inferred geometry."""
    return assembly_manager.add_point_inferred_constraint(occurrence1_index, occurrence2_index)


def assembly_set_relation_range(
    relation_index: int,
    ranged_offset: bool | None = None,
    ranged_angle: bool | None = None,
    range_high: float | None = None,
    range_low: float | None = None,
) -> dict:
    """Set range properties on a constraint (RangedOffset/Angle, RangeHigh/Low).

    Allows a relation to move within a range instead of being fixed.
    Offset values in meters, angle values in degrees.
    """
    return assembly_manager.set_relation_range(
        relation_index, ranged_offset, ranged_angle, range_high, range_low
    )


def assembly_get_relation_offset(relation_index: int) -> dict:
    """Get the offset value from a planar relation (0-based index)."""
    return assembly_manager.get_relation_offset(relation_index)


def assembly_set_relation_offset(relation_index: int, offset: float) -> dict:
    """Set the offset value on a planar relation (0-based index). Offset in meters."""
    return assembly_manager.set_relation_offset(relation_index, offset)


def assembly_get_relation_angle(relation_index: int) -> dict:
    """Get the angle value from an angular relation (0-based index). Returns degrees."""
    return assembly_manager.get_relation_angle(relation_index)


def assembly_set_relation_angle(relation_index: int, angle: float) -> dict:
    """Set the angle on an angular relation (0-based index). Angle in degrees."""
    return assembly_manager.set_relation_angle(relation_index, angle)


def assembly_get_normals_aligned(relation_index: int) -> dict:
    """Get the NormalsAligned boolean from a relation (0-based index)."""
    return assembly_manager.get_normals_aligned(relation_index)


def assembly_set_normals_aligned(relation_index: int, aligned: bool) -> dict:
    """Set the NormalsAligned boolean on a relation (0-based index)."""
    return assembly_manager.set_normals_aligned(relation_index, aligned)


def assembly_suppress_relation(relation_index: int) -> dict:
    """Suppress an assembly relation (0-based index)."""
    return assembly_manager.suppress_relation(relation_index)


def assembly_unsuppress_relation(relation_index: int) -> dict:
    """Unsuppress an assembly relation (0-based index)."""
    return assembly_manager.unsuppress_relation(relation_index)


def assembly_get_relation_geometry(relation_index: int) -> dict:
    """Get geometry info (occurrence references) from a relation (0-based index)."""
    return assembly_manager.get_relation_geometry(relation_index)


def assembly_get_gear_ratio(relation_index: int) -> dict:
    """Get gear ratio values (RatioValue1, RatioValue2) from a gear relation (0-based index)."""
    return assembly_manager.get_gear_ratio(relation_index)


# ============================================================================
# BATCH 8: ASSEMBLY OCCURRENCES & PROPERTIES
# ============================================================================


def assembly_add_family_member(
    file_path: str, family_member_name: str, x: float = 0, y: float = 0, z: float = 0
) -> dict:
    """Add a Family of Parts member to the assembly."""
    return assembly_manager.add_family_member(file_path, family_member_name, x, y, z)


def assembly_add_family_with_transform(
    file_path: str,
    family_member_name: str,
    origin_x: float = 0,
    origin_y: float = 0,
    origin_z: float = 0,
    angle_x: float = 0,
    angle_y: float = 0,
    angle_z: float = 0,
) -> dict:
    """Add a Family of Parts member with position and rotation (degrees)."""
    return assembly_manager.add_family_with_transform(
        file_path, family_member_name, origin_x, origin_y, origin_z, angle_x, angle_y, angle_z
    )


def assembly_add_by_template(file_path: str, template_name: str) -> dict:
    """Add a component to the assembly using a template."""
    return assembly_manager.add_by_template(file_path, template_name)


def assembly_add_adjustable_part(file_path: str, x: float = 0, y: float = 0, z: float = 0) -> dict:
    """Add a part as an adjustable part to the assembly."""
    return assembly_manager.add_adjustable_part(file_path, x, y, z)


def assembly_reorder_occurrence(component_index: int, target_index: int) -> dict:
    """Reorder an occurrence in the assembly tree (0-based indices)."""
    return assembly_manager.reorder_occurrence(component_index, target_index)


def assembly_put_transform_euler(
    component_index: int,
    x: float,
    y: float,
    z: float,
    rx: float,
    ry: float,
    rz: float,
) -> dict:
    """Set a component's transform using Euler angles (degrees)."""
    return assembly_manager.put_transform_euler(component_index, x, y, z, rx, ry, rz)


def assembly_put_origin(component_index: int, x: float, y: float, z: float) -> dict:
    """Set a component's origin position (meters)."""
    return assembly_manager.put_origin(component_index, x, y, z)


def assembly_make_writable(component_index: int) -> dict:
    """Make a component writable (editable) in the assembly."""
    return assembly_manager.make_writable(component_index)


def assembly_swap_family_member(component_index: int, new_member_name: str) -> dict:
    """Swap a Family of Parts occurrence for a different family member."""
    return assembly_manager.swap_family_member(component_index, new_member_name)


def assembly_get_occurrence_bodies(component_index: int) -> dict:
    """Get body information from a specific component occurrence."""
    return assembly_manager.get_occurrence_bodies(component_index)


def assembly_get_occurrence_style(component_index: int) -> dict:
    """Get the style (appearance) of a component occurrence."""
    return assembly_manager.get_occurrence_style(component_index)


def assembly_is_tube(component_index: int) -> dict:
    """Check if a component occurrence is a tube."""
    return assembly_manager.is_tube(component_index)


def assembly_get_adjustable_part(component_index: int) -> dict:
    """Get adjustable part info from a component occurrence."""
    return assembly_manager.get_adjustable_part(component_index)


def assembly_get_face_style(component_index: int) -> dict:
    """Get the face style of a component occurrence."""
    return assembly_manager.get_face_style(component_index)


def assembly_add_family_with_matrix(
    family_file_path: str, member_name: str, matrix: list[float]
) -> dict:
    """Add a Family of Parts member with a 4x4 transformation matrix (16 floats)."""
    return assembly_manager.add_family_with_matrix(family_file_path, member_name, matrix)


def assembly_get_occurrence(internal_id: int) -> dict:
    """Get an occurrence by its internal ID (not by index)."""
    return assembly_manager.get_occurrence(internal_id)


# === Assembly Configurations ===


def assembly_list_configurations() -> dict:
    """List all configurations in the active assembly document."""
    return assembly_manager.list_configurations()


def assembly_add_configuration(name: str, config_type: int = 0) -> dict:
    """
    Add a new assembly configuration.

    Args:
        name: Name for the new configuration
        config_type: 0=Display (default), 1=Explode
    """
    return assembly_manager.add_configuration(name, config_type)


def assembly_apply_configuration(name: str) -> dict:
    """
    Activate a named assembly configuration.

    Args:
        name: Name of the configuration to activate
    """
    return assembly_manager.apply_configuration(name)


def assembly_delete_configuration(name: str) -> dict:
    """
    Delete a named assembly configuration.

    Args:
        name: Name of the configuration to delete
    """
    return assembly_manager.delete_configuration(name)


def assembly_detect_under_constrained() -> dict:
    """
    Detect which assembly components are under-constrained.

    Returns a list of components that have no positioning relations
    (and are not grounded), indicating they are free to move.
    """
    return assembly_manager.detect_under_constrained()


# === Assembly-Level Features ===


def assembly_diagnose_features_api() -> dict:
    """
    Discover the AssemblyFeatures COM API on the active assembly document.

    Lists all attributes and Add methods available on doc.AssemblyFeatures
    and doc-level pattern/mirror APIs. Run this first to verify the exact
    API before calling assembly feature creation methods.
    """
    return assembly_manager.diagnose_assembly_features_api()


def assembly_test_pattern(feature_names: list[str]) -> dict:
    """
    Diagnostic: probe AssemblyFeaturesPatterns.Add with every plausible
    argument combination to identify which avoids E_ACCESSDENIED.

    Tests (each attempt is isolated — undo on success, catch on failure):
      1. PatternType 0/1/2 with Profile=None
      2. PatternType 0 with the active accumulated sketch profile
      3. Single COM object (not wrapped in tuple) with PatternType=0
      4. NumberOfFeatures=0 with an empty array (error-change probe)
      5. PatternType 0/1/2 with a fresh Points2d profile on AsmRefPlanes.Item(1)

    Also returns:
      - patterns_dir: all public attributes on the Patterns collection
      - patterns_all_methods_typeinfo: full GetTypeInfo dump (all methods, not
        just Add) so non-Add methods on the collection are visible
      - doc_edit_methods: doc attributes matching 'undo'/'begin'/'edit'/'mode'
      - feature_validated_live: confirms the COM object is alive before testing

    Args:
        feature_names: Names of existing assembly features to test with
                       (use assembly_list_features to discover them)
    """
    return assembly_manager.test_assembly_pattern(feature_names)


def assembly_create_extruded_cutout(
    depth: float,
    direction: str = "Normal",
    through_all: bool = False,
) -> dict:
    """
    Create an assembly-level extruded cutout through multiple components.

    Requires a closed sketch profile on the assembly document (created via
    create_sketch / draw_* / close_sketch with an assembly doc active).

    Args:
        depth: Cut depth in meters (ignored when through_all=True)
        direction: 'Normal' (default) or 'Reverse'
        through_all: If True, cut through all components
    """
    return assembly_manager.create_assembly_extruded_cutout(depth, direction, through_all)


def assembly_create_extruded_protrusion(
    depth: float,
    direction: str = "Normal",
) -> dict:
    """
    Create an assembly-level extruded protrusion across multiple components.

    Requires a closed sketch profile on the assembly document.

    Args:
        depth: Protrusion depth in meters
        direction: 'Normal' (default) or 'Reverse'
    """
    return assembly_manager.create_assembly_extruded_protrusion(depth, direction)


def assembly_create_hole(
    depth: float,
    direction: str = "Normal",
    through_all: bool = False,
) -> dict:
    """
    Create an assembly-level hole through multiple components.

    Requires a closed circular sketch profile on the assembly document.

    Args:
        depth: Hole depth in meters (ignored when through_all=True)
        direction: 'Normal' (default) or 'Reverse'
        through_all: If True, drill through all components
    """
    return assembly_manager.create_assembly_hole(depth, direction, through_all)


def assembly_create_revolved_cutout(
    angle: float = 360.0,
    direction: str = "Normal",
) -> dict:
    """
    Create an assembly-level revolved cutout across multiple components.

    Requires a closed sketch profile with a revolution axis set on the
    assembly document (use set_axis_of_revolution first).

    Args:
        angle: Revolution angle in degrees (default 360)
        direction: 'Normal' (default) or 'Reverse'
    """
    return assembly_manager.create_assembly_revolved_cutout(angle, direction)


def assembly_create_revolved_protrusion(
    angle: float = 360.0,
    direction: str = "Normal",
) -> dict:
    """
    Create an assembly-level revolved protrusion.

    Requires a closed sketch profile with a revolution axis on the assembly doc.

    Args:
        angle: Revolution angle in degrees (default 360)
        direction: 'Normal' (default) or 'Reverse'
    """
    return assembly_manager.create_assembly_revolved_protrusion(angle, direction)


def assembly_create_mirror(
    feature_names: list[str],
    plane_index: int,
    mirror_type: int = 0,
) -> dict:
    """
    NOT SUPPORTED — AssemblyFeaturesMirrors.Add is not accessible via COM automation.

    The Solid Edge COM API returns E_ACCESSDENIED for all combinations of arguments
    to AssemblyFeaturesMirrors.Add. This operation must be performed interactively
    through the Solid Edge UI.
    """
    return assembly_manager.create_assembly_mirror(feature_names, plane_index, mirror_type)


def assembly_create_pattern_rectangular(
    feature_names: list[str],
    x_count: int,
    x_spacing: float,
    y_count: int = 1,
    y_spacing: float = 0.0,
) -> dict:
    """
    NOT SUPPORTED — AssemblyFeaturesPatterns.Add is not accessible via COM automation.

    The Solid Edge COM API returns E_ACCESSDENIED for all combinations of arguments
    to AssemblyFeaturesPatterns.Add (all PatternType values, all Profile types including
    None, Points2d, and live profiles).

    To create a rectangular grid of assembly holes programmatically, use
    assembly_create_hole_pattern instead.
    """
    return assembly_manager.create_assembly_pattern_rectangular(
        feature_names, x_count, x_spacing, y_count, y_spacing
    )


def assembly_create_pattern_circular(
    feature_names: list[str],
    count: int,
    angle: float = 360.0,
    axis_plane_index: int = 1,
    radius: float = 0.05,
) -> dict:
    """
    NOT SUPPORTED — AssemblyFeaturesPatterns.Add is not accessible via COM automation.

    The Solid Edge COM API returns E_ACCESSDENIED for all combinations of arguments.
    This operation must be performed interactively through the Solid Edge UI.
    """
    return assembly_manager.create_assembly_pattern_circular(
        feature_names, count, angle, axis_plane_index, radius
    )


def assembly_create_hole_pattern(
    x_count: int,
    x_spacing: float,
    y_count: int,
    y_spacing: float,
    depth: float,
    circle_radius: float,
    center_x: float = 0.0,
    center_y: float = 0.0,
    plane_index: int = 1,
    direction: str = "Normal",
    through_all: bool = False,
) -> dict:
    """
    Create a rectangular grid of assembly holes via repeated hole creation.

    Workaround for the unavailable AssemblyFeaturesPatterns.Add COM API.
    Draws a fresh circular sketch profile at each grid position and calls
    AssemblyFeaturesHoles.Add for each cell, producing x_count × y_count
    individual hole features in a single call.

    Args:
        x_count: Number of holes in X direction (>= 1)
        x_spacing: Spacing between X holes in meters
        y_count: Number of holes in Y direction (>= 1)
        y_spacing: Spacing between Y holes in meters
        depth: Hole depth in meters (ignored when through_all=True)
        circle_radius: Radius of each hole circle in meters
        center_x: X coordinate of the first hole center on the sketch plane (meters)
        center_y: Y coordinate of the first hole center on the sketch plane (meters)
        plane_index: 1-based AsmRefPlanes index to sketch on (default 1 = Top/XY)
        direction: 'Normal' (default) or 'Reverse'
        through_all: If True, drill through all components
    """
    return assembly_manager.create_assembly_hole_pattern(
        x_count,
        x_spacing,
        y_count,
        y_spacing,
        depth,
        circle_radius,
        center_x,
        center_y,
        plane_index,
        direction,
        through_all,
    )


def assembly_list_features() -> dict:
    """
    List all assembly features grouped by collection name.

    Returns a dict mapping each non-empty AssemblyFeatures sub-collection
    (AssemblyFeaturesHoles, AssemblyFeaturesExtrudedCutouts, etc.) to the
    list of feature names it contains.  Use the returned names as input to
    assembly_create_mirror and assembly_create_pattern_*.
    """
    return assembly_manager.list_assembly_features()


# ============================================================================
# ASSEMBLY GROUPS
# ============================================================================


def assembly_list_groups() -> dict:
    """List all component groups in the active assembly."""
    return assembly_manager.list_assembly_groups()


def assembly_get_group_info(group_index: int) -> dict:
    """Get details of an assembly group by 0-based index (name, members)."""
    return assembly_manager.get_assembly_group_info(group_index)


def assembly_create_group(name: str, component_indices: list[int]) -> dict:
    """Create a named group of assembly components by 0-based occurrence indices."""
    return assembly_manager.create_assembly_group(name, component_indices)


def register(mcp):
    """Register assembly tools with the MCP server."""
    mcp.tool()(assembly_add_component)
    mcp.tool()(assembly_list_components)
    mcp.tool()(assembly_create_mate)
    mcp.tool()(assembly_add_align)
    mcp.tool()(assembly_add_planar_align)
    mcp.tool()(assembly_add_axial_align)
    mcp.tool()(assembly_add_angle)
    mcp.tool()(assembly_get_component_info)
    mcp.tool()(assembly_update_component_position)
    mcp.tool()(assembly_pattern_component)
    mcp.tool()(assembly_suppress_component)
    mcp.tool()(assembly_get_bounding_box)
    mcp.tool()(assembly_get_bom)
    mcp.tool()(assembly_get_relations)
    mcp.tool()(assembly_get_tree)
    mcp.tool()(assembly_set_component_visibility)
    mcp.tool()(assembly_delete_component)
    mcp.tool()(assembly_ground_component)
    mcp.tool()(assembly_check_interference)
    mcp.tool()(assembly_replace_component)
    mcp.tool()(assembly_get_component_transform)
    mcp.tool()(assembly_get_structured_bom)
    mcp.tool()(assembly_set_component_color)
    mcp.tool()(assembly_occurrence_move)
    mcp.tool()(assembly_occurrence_rotate)
    mcp.tool()(assembly_set_component_transform)
    mcp.tool()(assembly_set_component_origin)
    mcp.tool()(assembly_mirror_component)
    mcp.tool()(assembly_get_occurrence_count)
    mcp.tool()(assembly_is_subassembly)
    mcp.tool()(assembly_get_component_display_name)
    mcp.tool()(assembly_get_occurrence_document)
    mcp.tool()(assembly_get_sub_occurrences)
    mcp.tool()(assembly_add_component_with_transform)
    mcp.tool()(assembly_delete_relation)
    mcp.tool()(assembly_get_relation_info)
    mcp.tool()(assembly_add_planar_relation)
    mcp.tool()(assembly_add_axial_relation)
    mcp.tool()(assembly_add_angular_relation)
    mcp.tool()(assembly_add_point_relation)
    mcp.tool()(assembly_add_tangent_relation)
    mcp.tool()(assembly_add_gear_relation)
    # Tier 2: Additional assembly constraint types (8 tools)
    mcp.tool()(assembly_add_center_plane)
    mcp.tool()(assembly_add_axial_with_offset)
    mcp.tool()(assembly_add_rigid_set)
    mcp.tool()(assembly_add_barrel_cam)
    mcp.tool()(assembly_add_planar_cam)
    mcp.tool()(assembly_add_path)
    mcp.tool()(assembly_add_point_inferred)
    mcp.tool()(assembly_set_relation_range)
    mcp.tool()(assembly_get_relation_offset)
    mcp.tool()(assembly_set_relation_offset)
    mcp.tool()(assembly_get_relation_angle)
    mcp.tool()(assembly_set_relation_angle)
    mcp.tool()(assembly_get_normals_aligned)
    mcp.tool()(assembly_set_normals_aligned)
    mcp.tool()(assembly_suppress_relation)
    mcp.tool()(assembly_unsuppress_relation)
    mcp.tool()(assembly_get_relation_geometry)
    mcp.tool()(assembly_get_gear_ratio)
    # Batch 8: Assembly Occurrences & Properties
    mcp.tool()(assembly_add_family_member)
    mcp.tool()(assembly_add_family_with_transform)
    mcp.tool()(assembly_add_by_template)
    mcp.tool()(assembly_add_adjustable_part)
    mcp.tool()(assembly_reorder_occurrence)
    mcp.tool()(assembly_put_transform_euler)
    mcp.tool()(assembly_put_origin)
    mcp.tool()(assembly_make_writable)
    mcp.tool()(assembly_swap_family_member)
    mcp.tool()(assembly_get_occurrence_bodies)
    mcp.tool()(assembly_get_occurrence_style)
    mcp.tool()(assembly_is_tube)
    mcp.tool()(assembly_get_adjustable_part)
    mcp.tool()(assembly_get_face_style)
    mcp.tool()(assembly_add_family_with_matrix)
    mcp.tool()(assembly_get_occurrence)
    # Batch 9: Configurations + constraint detection (5)
    mcp.tool()(assembly_list_configurations)
    mcp.tool()(assembly_add_configuration)
    mcp.tool()(assembly_apply_configuration)
    mcp.tool()(assembly_delete_configuration)
    mcp.tool()(assembly_detect_under_constrained)
    # Batch 10: Assembly-level features (11)
    mcp.tool()(assembly_diagnose_features_api)
    mcp.tool()(assembly_test_pattern)
    mcp.tool()(assembly_create_extruded_cutout)
    mcp.tool()(assembly_create_extruded_protrusion)
    mcp.tool()(assembly_create_hole)
    mcp.tool()(assembly_create_revolved_cutout)
    mcp.tool()(assembly_create_revolved_protrusion)
    mcp.tool()(assembly_create_mirror)
    mcp.tool()(assembly_create_pattern_rectangular)
    mcp.tool()(assembly_create_pattern_circular)
    mcp.tool()(assembly_create_hole_pattern)
    mcp.tool()(assembly_list_features)
    # Assembly Groups (3)
    mcp.tool()(assembly_list_groups)
    mcp.tool()(assembly_get_group_info)
    mcp.tool()(assembly_create_group)
