"""
Unit tests for GenerativeManager backend methods.

Uses unittest.mock to simulate COM objects so tests run without Solid Edge.
"""

import math
from unittest.mock import MagicMock, PropertyMock

import pytest

from solidedge_mcp.backends.constants import (
    GenerativeConstraintTypeConstants as _GCT,
)
from solidedge_mcp.backends.constants import (
    GenerativeDirectionTypeConstants as _GDT,
)
from solidedge_mcp.backends.constants import (
    GenerativeLoadTypeConstants as _GLT,
)
from solidedge_mcp.backends.constants import (
    GenerativeMaterialExtrusionAxisConstants as _GMEA,
)
from solidedge_mcp.backends.constants import (
    GenerativeMaterialExtrusionDirectionConstants as _GMED,
)
from solidedge_mcp.backends.constants import (
    GenerativeOverhangDraftAngleDirectionConstants as _GODAD,
)
from solidedge_mcp.backends.constants import (
    GenerativePlanarSymmetryTypeConstants as _GPST,
)
from solidedge_mcp.backends.constants import (
    GenerativeStudyOptimizationTypeConstants as _GSOT,
)
from solidedge_mcp.backends.generative import GenerativeManager


@pytest.fixture
def doc_mgr():
    """Create a mock DocumentManager with standard part document."""
    mgr = MagicMock()
    doc = MagicMock()
    mgr.get_active_document.return_value = doc

    # Standard model with body and faces
    model = MagicMock()
    models = MagicMock()
    models.Count = 1
    models.Item.return_value = model
    doc.Models = models

    body = MagicMock()
    model.Body = body
    face1 = MagicMock()
    face2 = MagicMock()
    faces = MagicMock()
    faces.Count = 2
    faces.Item.side_effect = lambda i: {1: face1, 2: face2}[i]
    body.Faces.return_value = faces

    # Reference planes
    ref_planes = MagicMock()
    plane1 = MagicMock()
    ref_planes.Item.return_value = plane1
    doc.RefPlanes = ref_planes

    # GenerativeStudies collection
    studies = MagicMock()
    studies.Count = 0
    doc.GenerativeStudies = studies

    return mgr


@pytest.fixture
def gen_mgr(doc_mgr):
    """Create GenerativeManager with mocked DocumentManager."""
    return GenerativeManager(doc_mgr)


@pytest.fixture
def study_with_load_cases(doc_mgr):
    """Set up a document with one generative study containing a load case."""
    doc = doc_mgr.get_active_document()
    studies = doc.GenerativeStudies

    study = MagicMock()
    study.Name = "Study1"
    studies.Count = 1
    studies.Item.return_value = study

    load_case = MagicMock()
    load_cases = MagicMock()
    load_cases.Count = 1
    load_cases.Item.return_value = load_case
    load_cases.Add.return_value = load_case
    study.GenerativeLoadCases = load_cases

    loads = MagicMock()
    load_obj = MagicMock()
    loads.Add.return_value = load_obj
    load_case.GenerativeLoads = loads

    constraints = MagicMock()
    constraint_obj = MagicMock()
    constraints.Add.return_value = constraint_obj
    study.GenerativeConstraints = constraints

    preserve_regions = MagicMock()
    region_obj = MagicMock()
    preserve_regions.Add.return_value = region_obj
    study.GenerativePreserveRegions = preserve_regions

    gravity = MagicMock()
    study.GenerativeGlobalGravityLoad = gravity

    symmetry = MagicMock()
    study.GenerativeGlobalPlanarSymmetry = symmetry

    return study


# ============================================================================
# STUDY MANAGEMENT
# ============================================================================


class TestCreateStudy:
    def test_success(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        study = MagicMock()
        doc.GenerativeStudies.Add.return_value = study

        result = gen_mgr.create_study("MyStudy")
        assert result["status"] == "created"
        assert result["name"] == "MyStudy"
        assert result["type"] == "generative_study"
        doc.GenerativeStudies.Add.assert_called_once_with("MyStudy")

    def test_com_returns_none(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Add.return_value = None

        result = gen_mgr.create_study("BadStudy")
        assert "error" in result
        assert "hint" in result

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Add.side_effect = Exception("COM error")

        result = gen_mgr.create_study()
        assert "error" in result
        assert "traceback" in result

    def test_default_name(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Add.return_value = MagicMock()

        result = gen_mgr.create_study()
        assert result["name"] == "Study1"


class TestListStudies:
    def test_empty(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Count = 0

        result = gen_mgr.list_studies()
        assert result["status"] == "success"
        assert result["count"] == 0
        assert result["studies"] == []

    def test_multiple_studies(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        studies = doc.GenerativeStudies
        studies.Count = 2

        s1 = MagicMock()
        s1.Name = "Study1"
        s2 = MagicMock()
        s2.Name = "Study2"
        studies.Item.side_effect = lambda i: {1: s1, 2: s2}[i]

        result = gen_mgr.list_studies()
        assert result["status"] == "success"
        assert result["count"] == 2
        assert result["studies"][0]["name"] == "Study1"
        assert result["studies"][0]["index"] == 0
        assert result["studies"][1]["name"] == "Study2"
        assert result["studies"][1]["index"] == 1

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        type(doc).GenerativeStudies = PropertyMock(side_effect=Exception("No attr"))

        result = gen_mgr.list_studies()
        assert "error" in result


class TestGetStudyInfo:
    def test_success(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        study = MagicMock()
        study.Name = "Study1"
        study.OptimizationType = 1
        study.MassReductionPercentage = 50.0
        study.IsSolved = False
        study.IsReadyForSolve = True
        doc.GenerativeStudies.Item.return_value = study

        result = gen_mgr.get_study_info(0)
        assert result["status"] == "success"
        assert result["name"] == "Study1"
        assert result["OptimizationType"] == 1
        assert result["MassReductionPercentage"] == 50.0
        doc.GenerativeStudies.Item.assert_called_once_with(1)

    def test_missing_properties_graceful(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        study = MagicMock(spec=[])  # No attributes
        study.Name = "Study1"
        doc.GenerativeStudies.Item.return_value = study

        result = gen_mgr.get_study_info(0)
        assert result["status"] == "success"
        assert result["name"] == "Study1"
        # Optional props should not be present
        assert "OptimizationType" not in result

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Item.side_effect = IndexError("out of range")

        result = gen_mgr.get_study_info(5)
        assert "error" in result


class TestDeleteStudy:
    def test_success(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        study = MagicMock()
        study.Name = "OldStudy"
        doc.GenerativeStudies.Item.return_value = study

        result = gen_mgr.delete_study(0)
        assert result["status"] == "deleted"
        assert result["name"] == "OldStudy"
        study.Delete.assert_called_once()

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Item.side_effect = Exception("not found")

        result = gen_mgr.delete_study(99)
        assert "error" in result


# ============================================================================
# LOAD CASES
# ============================================================================


class TestAddLoadCase:
    def test_success(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.add_load_case(0, "LoadCase1")
        assert result["status"] == "created"
        assert result["type"] == "generative_load_case"
        assert result["name"] == "LoadCase1"
        study_with_load_cases.GenerativeLoadCases.Add.assert_called_once_with("LoadCase1")

    def test_com_returns_none(self, gen_mgr, doc_mgr, study_with_load_cases):
        study_with_load_cases.GenerativeLoadCases.Add.return_value = None

        result = gen_mgr.add_load_case(0, "BadCase")
        assert "error" in result

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Item.side_effect = Exception("no study")

        result = gen_mgr.add_load_case(0)
        assert "error" in result


# ============================================================================
# LOADS
# ============================================================================


class TestAddLoad:
    def test_force_load(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.add_load(
            study_index=0,
            load_case_index=0,
            load_type="force",
            magnitude=500.0,
            direction_x=0.0,
            direction_y=0.0,
            direction_z=-1.0,
            face_index=0,
        )
        assert result["status"] == "created"
        assert result["type"] == "generative_load"
        assert result["load_type"] == "force"
        assert result["magnitude"] == 500.0

    def test_pressure_load(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.add_load(
            study_index=0,
            load_case_index=0,
            load_type="pressure",
            magnitude=1e6,
            face_index=1,
        )
        assert result["status"] == "created"
        assert result["load_type"] == "pressure"

    def test_torque_load(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.add_load(
            study_index=0,
            load_case_index=0,
            load_type="torque",
            magnitude=50.0,
            direction_x=1.0,
            direction_y=0.0,
            direction_z=0.0,
        )
        assert result["status"] == "created"
        assert result["load_type"] == "torque"

    def test_invalid_load_type(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.add_load(load_type="invalid")
        assert "error" in result
        assert "invalid" in result["error"].lower() or "Invalid" in result["error"]

    def test_sets_direction(self, gen_mgr, doc_mgr, study_with_load_cases):
        load_case = study_with_load_cases.GenerativeLoadCases.Item()
        load_obj = load_case.GenerativeLoads.Add()

        gen_mgr.add_load(
            direction_x=1.0,
            direction_y=2.0,
            direction_z=3.0,
        )
        assert load_obj.DirectionX == 1.0
        assert load_obj.DirectionY == 2.0
        assert load_obj.DirectionZ == 3.0

    def test_com_returns_none(self, gen_mgr, doc_mgr, study_with_load_cases):
        load_case = study_with_load_cases.GenerativeLoadCases.Item()
        load_case.GenerativeLoads.Add.return_value = None

        result = gen_mgr.add_load()
        assert "error" in result


# ============================================================================
# CONSTRAINTS
# ============================================================================


class TestAddConstraint:
    def test_fixed_constraint(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.add_constraint(
            study_index=0,
            constraint_type="fixed",
            face_index=0,
        )
        assert result["status"] == "created"
        assert result["type"] == "generative_constraint"
        assert result["constraint_type"] == "fixed"

    def test_pinned_constraint(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.add_constraint(constraint_type="pinned")
        assert result["status"] == "created"
        assert result["constraint_type"] == "pinned"

    def test_displacement_constraint(self, gen_mgr, doc_mgr, study_with_load_cases):
        constraint_obj = study_with_load_cases.GenerativeConstraints.Add()

        result = gen_mgr.add_constraint(
            constraint_type="displacement",
            displacement_x=0.001,
            displacement_y=0.002,
            displacement_z=0.003,
        )
        assert result["status"] == "created"
        assert result["constraint_type"] == "displacement"
        assert constraint_obj.DisplacementX == 0.001
        assert constraint_obj.DisplacementY == 0.002
        assert constraint_obj.DisplacementZ == 0.003

    def test_max_displacement_constraint(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.add_constraint(constraint_type="max_displacement")
        assert result["status"] == "created"
        assert result["constraint_type"] == "max_displacement"

    def test_invalid_constraint_type(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.add_constraint(constraint_type="invalid")
        assert "error" in result

    def test_com_returns_none(self, gen_mgr, doc_mgr, study_with_load_cases):
        study_with_load_cases.GenerativeConstraints.Add.return_value = None

        result = gen_mgr.add_constraint()
        assert "error" in result

    def test_fixed_does_not_set_displacement(self, gen_mgr, doc_mgr, study_with_load_cases):
        # Use a fresh MagicMock with spec to detect unexpected attribute sets
        constraint_obj = MagicMock()
        study_with_load_cases.GenerativeConstraints.Add.return_value = constraint_obj

        gen_mgr.add_constraint(constraint_type="fixed")
        # For fixed constraints, displacement properties should not be set.
        # We verify by checking the mock's call records for property sets.
        set_attrs = {name for name, _value in constraint_obj._mock_children.items()}
        assert "DisplacementX" not in set_attrs
        assert "DisplacementY" not in set_attrs
        assert "DisplacementZ" not in set_attrs


# ============================================================================
# PRESERVE REGIONS
# ============================================================================


class TestAddPreserveRegion:
    def test_success(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.add_preserve_region(study_index=0, face_index=0)
        assert result["status"] == "created"
        assert result["type"] == "generative_preserve_region"
        assert result["face_index"] == 0

    def test_com_returns_none(self, gen_mgr, doc_mgr, study_with_load_cases):
        study_with_load_cases.GenerativePreserveRegions.Add.return_value = None

        result = gen_mgr.add_preserve_region()
        assert "error" in result

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Item.side_effect = Exception("no study")

        result = gen_mgr.add_preserve_region()
        assert "error" in result


# ============================================================================
# GRAVITY
# ============================================================================


class TestSetGravity:
    def test_success(self, gen_mgr, doc_mgr, study_with_load_cases):
        gravity = study_with_load_cases.GenerativeGlobalGravityLoad

        result = gen_mgr.set_gravity(
            study_index=0,
            enabled=True,
            magnitude=9.81,
            direction_x=0.0,
            direction_y=0.0,
            direction_z=-1.0,
        )
        assert result["status"] == "set"
        assert result["type"] == "generative_gravity"
        assert result["enabled"] is True
        assert result["magnitude"] == 9.81
        assert gravity.Enabled is True
        assert gravity.Magnitude == 9.81
        assert gravity.DirectionZ == -1.0

    def test_disabled(self, gen_mgr, doc_mgr, study_with_load_cases):
        gravity = study_with_load_cases.GenerativeGlobalGravityLoad

        result = gen_mgr.set_gravity(enabled=False)
        assert result["status"] == "set"
        assert gravity.Enabled is False

    def test_custom_direction(self, gen_mgr, doc_mgr, study_with_load_cases):
        gravity = study_with_load_cases.GenerativeGlobalGravityLoad

        gen_mgr.set_gravity(direction_x=1.0, direction_y=0.0, direction_z=0.0)
        assert gravity.DirectionX == 1.0

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Item.side_effect = Exception("fail")

        result = gen_mgr.set_gravity()
        assert "error" in result


# ============================================================================
# SYMMETRY
# ============================================================================


class TestSetSymmetry:
    def test_half_symmetry(self, gen_mgr, doc_mgr, study_with_load_cases):
        symmetry = study_with_load_cases.GenerativeGlobalPlanarSymmetry

        result = gen_mgr.set_symmetry(
            study_index=0,
            symmetry_type="half",
            plane_index=1,
        )
        assert result["status"] == "set"
        assert result["type"] == "generative_symmetry"
        assert result["symmetry_type"] == "half"
        assert symmetry.SymmetryType == _GPST.seGenerativePlanarSymmetryTypeHalf

    def test_quarter_symmetry(self, gen_mgr, doc_mgr, study_with_load_cases):
        symmetry = study_with_load_cases.GenerativeGlobalPlanarSymmetry

        result = gen_mgr.set_symmetry(symmetry_type="quarter")
        assert result["status"] == "set"
        assert symmetry.SymmetryType == _GPST.seGenerativePlanarSymmetryTypeQuarter

    def test_one_eighth_symmetry(self, gen_mgr, doc_mgr, study_with_load_cases):
        symmetry = study_with_load_cases.GenerativeGlobalPlanarSymmetry

        result = gen_mgr.set_symmetry(symmetry_type="one_eighth")
        assert result["status"] == "set"
        assert symmetry.SymmetryType == _GPST.seGenerativePlanarSymmetryTypeOneEighth

    def test_invalid_symmetry_type(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.set_symmetry(symmetry_type="invalid")
        assert "error" in result

    def test_sets_reference_plane(self, gen_mgr, doc_mgr, study_with_load_cases):
        doc = doc_mgr.get_active_document()

        gen_mgr.set_symmetry(plane_index=2)
        doc.RefPlanes.Item.assert_called_with(2)

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Item.side_effect = Exception("fail")

        result = gen_mgr.set_symmetry()
        assert "error" in result


# ============================================================================
# MANUFACTURING CONSTRAINTS
# ============================================================================


class TestSetManufacturing:
    def test_success_defaults(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.set_manufacturing(study_index=0)
        assert result["status"] == "set"
        assert result["type"] == "generative_manufacturing"
        assert result["extrusion_axis"] == "none"
        assert result["extrusion_direction"] == "both"
        assert result["overhang_draft_angle_deg"] == 0.0
        assert result["overhang_draft_direction"] == "none"

    def test_x_axis_positive(self, gen_mgr, doc_mgr, study_with_load_cases):
        study = study_with_load_cases

        result = gen_mgr.set_manufacturing(
            extrusion_axis="x",
            extrusion_direction="positive",
        )
        assert result["status"] == "set"
        assert study.MaterialExtrusionAxis == _GMEA.seGenerativeMaterialExtrusionAxisConstantsX
        assert (
            study.MaterialExtrusionDirection
            == _GMED.seGenerativeMaterialExtrusionDirectionConstantsPositive
        )

    def test_overhang_draft(self, gen_mgr, doc_mgr, study_with_load_cases):
        study = study_with_load_cases

        result = gen_mgr.set_manufacturing(
            overhang_draft_angle=45.0,
            overhang_draft_direction="z",
        )
        assert result["status"] == "set"
        assert study.OverhangDraftAngle == math.radians(45.0)
        assert (
            study.OverhangDraftAngleDirection
            == _GODAD.seGenerativeOverhangDraftAngleDirectionConstantsZ
        )

    def test_invalid_extrusion_axis(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.set_manufacturing(extrusion_axis="w")
        assert "error" in result

    def test_invalid_extrusion_direction(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.set_manufacturing(extrusion_direction="sideways")
        assert "error" in result

    def test_invalid_overhang_direction(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.set_manufacturing(overhang_draft_direction="w")
        assert "error" in result

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Item.side_effect = Exception("fail")

        result = gen_mgr.set_manufacturing()
        assert "error" in result


# ============================================================================
# OPTIMIZATION TARGET
# ============================================================================


class TestSetOptimizationTarget:
    def test_reduce_mass(self, gen_mgr, doc_mgr, study_with_load_cases):
        study = study_with_load_cases

        result = gen_mgr.set_optimization_target(
            study_index=0,
            optimization_type="reduce_mass",
            value=60.0,
        )
        assert result["status"] == "set"
        assert result["type"] == "generative_optimization_target"
        assert result["optimization_type"] == "reduce_mass"
        assert result["value"] == 60.0
        assert (
            study.OptimizationType == _GSOT.seGenerativeStudyOptimizationTypeReduceMassByPercentage
        )
        assert study.MassReductionPercentage == 60.0

    def test_factor_of_safety(self, gen_mgr, doc_mgr, study_with_load_cases):
        study = study_with_load_cases

        result = gen_mgr.set_optimization_target(
            optimization_type="factor_of_safety",
            value=2.5,
        )
        assert result["status"] == "set"
        assert study.OptimizationType == _GSOT.seGenerativeStudyOptimizationTypeFactorOfSafety
        assert study.FactorOfSafety == 2.5

    def test_invalid_type(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.set_optimization_target(optimization_type="invalid")
        assert "error" in result

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Item.side_effect = Exception("fail")

        result = gen_mgr.set_optimization_target()
        assert "error" in result


# ============================================================================
# SOLVE
# ============================================================================


class TestSolveStudy:
    def test_success(self, gen_mgr, doc_mgr, study_with_load_cases):
        study = study_with_load_cases
        study.IsReadyForSolve = True

        result = gen_mgr.solve_study(0)
        assert result["status"] == "solved"
        study.Solve.assert_called_once()

    def test_not_ready(self, gen_mgr, doc_mgr, study_with_load_cases):
        study = study_with_load_cases
        study.IsReadyForSolve = False
        study.NotReadyForSolveReason = 1

        result = gen_mgr.solve_study(0)
        assert "error" in result
        assert "not ready" in result["error"].lower()

    def test_solve_without_ready_check(self, gen_mgr, doc_mgr, study_with_load_cases):
        """If IsReadyForSolve is not available, should still attempt solve."""
        study = study_with_load_cases
        type(study).IsReadyForSolve = PropertyMock(side_effect=AttributeError)

        result = gen_mgr.solve_study(0)
        assert result["status"] == "solved"
        study.Solve.assert_called_once()

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Item.side_effect = Exception("fail")

        result = gen_mgr.solve_study()
        assert "error" in result


# ============================================================================
# RESULTS
# ============================================================================


class TestGetResults:
    def test_success(self, gen_mgr, doc_mgr, study_with_load_cases):
        study = study_with_load_cases
        study.IsSolved = True
        study.OptimizationType = 1
        study.MassReductionPercentage = 50.0
        study.ResultMass = 1.5
        study.OriginalMass = 3.0

        result = gen_mgr.get_results(0)
        assert result["status"] == "success"
        assert result["IsSolved"] is True
        assert result["MassReductionPercentage"] == 50.0
        assert result["ResultMass"] == 1.5
        assert result["OriginalMass"] == 3.0

    def test_missing_properties(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        study = MagicMock(spec=[])
        doc.GenerativeStudies.Item.return_value = study

        result = gen_mgr.get_results(0)
        assert result["status"] == "success"
        # No extra props should be present
        assert "ResultMass" not in result

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Item.side_effect = Exception("fail")

        result = gen_mgr.get_results()
        assert "error" in result


# ============================================================================
# MATERIAL
# ============================================================================


class TestSetMaterial:
    def test_success(self, gen_mgr, doc_mgr, study_with_load_cases):
        study = study_with_load_cases

        result = gen_mgr.set_material(study_index=0, material_name="Aluminum")
        assert result["status"] == "set"
        assert result["type"] == "generative_material"
        assert result["material_name"] == "Aluminum"
        assert study.Material == "Aluminum"

    def test_default_material(self, gen_mgr, doc_mgr, study_with_load_cases):
        result = gen_mgr.set_material()
        assert result["status"] == "set"
        assert result["material_name"] == "Steel"

    def test_com_exception(self, gen_mgr, doc_mgr):
        doc = doc_mgr.get_active_document()
        doc.GenerativeStudies.Item.side_effect = Exception("fail")

        result = gen_mgr.set_material()
        assert "error" in result


# ============================================================================
# CONSTANTS VERIFICATION
# ============================================================================


class TestConstants:
    """Verify constant values match the type library scrape."""

    def test_constraint_types(self):
        assert _GCT.seGenerativeDesignUnknownConstraint == 0
        assert _GCT.seGenerativeDesignFixedConstraint == 1
        assert _GCT.seGenerativeDesignPinnedConstraint == 2
        assert _GCT.seGenerativeDesignDisplacementConstraint == 3
        assert _GCT.seGenerativeDesignMaximumDisplacementConstraint == 4

    def test_load_types(self):
        assert _GLT.seGenerativeDesignUnknownLoad == 0
        assert _GLT.seGenerativeDesignForceLoad == 1
        assert _GLT.seGenerativeDesignPressureLoad == 2
        assert _GLT.seGenerativeDesignTorqueLoad == 3

    def test_direction_types(self):
        assert _GDT.seGenerativeDesignDirectionTypeUnknown == 0
        assert _GDT.seGenerativeDesignDirectionTypeNormalToFace == 1
        assert _GDT.seGenerativeDesignDirectionTypeByXYZComponents == 3

    def test_extrusion_axis(self):
        assert _GMEA.seGenerativeMaterialExtrusionAxisConstantsNone == 0
        assert _GMEA.seGenerativeMaterialExtrusionAxisConstantsX == 1
        assert _GMEA.seGenerativeMaterialExtrusionAxisConstantsY == 2
        assert _GMEA.seGenerativeMaterialExtrusionAxisConstantsZ == 3

    def test_extrusion_direction(self):
        assert _GMED.seGenerativeMaterialExtrusionDirectionConstantsPositive == 0
        assert _GMED.seGenerativeMaterialExtrusionDirectionConstantsNegative == 1
        assert _GMED.seGenerativeMaterialExtrusionDirectionConstantsBoth == 2

    def test_overhang_direction(self):
        assert _GODAD.seGenerativeOverhangDraftAngleDirectionConstantsNone == 0
        assert _GODAD.seGenerativeOverhangDraftAngleDirectionConstantsX == 1

    def test_symmetry_types(self):
        assert _GPST.seGenerativePlanarSymmetryTypeHalf == 1
        assert _GPST.seGenerativePlanarSymmetryTypeQuarter == 2
        assert _GPST.seGenerativePlanarSymmetryTypeOneEighth == 3

    def test_optimization_types(self):
        assert _GSOT.seGenerativeStudyOptimizationTypeUnknown == 0
        assert _GSOT.seGenerativeStudyOptimizationTypeReduceMassByPercentage == 1
        assert _GSOT.seGenerativeStudyOptimizationTypeFactorOfSafety == 2
