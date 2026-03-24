"""Generative design automation for Solid Edge.

Provides COM automation for generative design studies, including study
management, load cases, loads, constraints, preserve regions, symmetry,
gravity, manufacturing constraints, optimization targets, solving, and
results retrieval.

All enum values are sourced from the Solid Edge type library
(constant.tlb / Part.tlb).
"""

import contextlib
import math
import traceback
from typing import Any

from .constants import (
    GenerativeConstraintTypeConstants as _GCT,
)
from .constants import (
    GenerativeDirectionTypeConstants as _GDT,
)
from .constants import (
    GenerativeLoadTypeConstants as _GLT,
)
from .constants import (
    GenerativeMaterialExtrusionAxisConstants as _GMEA,
)
from .constants import (
    GenerativeMaterialExtrusionDirectionConstants as _GMED,
)
from .constants import (
    GenerativeOverhangDraftAngleDirectionConstants as _GODAD,
)
from .constants import (
    GenerativePlanarSymmetryTypeConstants as _GPST,
)
from .constants import (
    GenerativeStudyOptimizationTypeConstants as _GSOT,
)


class GenerativeManager:
    """Manages generative design studies in Solid Edge."""

    def __init__(self, document_manager):
        self.doc_manager = document_manager

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _get_studies(self):
        """Return the GenerativeStudies collection from the active doc."""
        doc = self.doc_manager.get_active_document()
        return doc.GenerativeStudies

    def _get_study(self, study_index: int):
        """Return a single GenerativeStudy by 0-based index."""
        studies = self._get_studies()
        return studies.Item(study_index + 1)  # COM is 1-based

    def _get_face(self, face_index: int):
        """Return a face from the active model body (0-based index)."""
        doc = self.doc_manager.get_active_document()
        model = doc.Models.Item(1)
        body = model.Body
        faces = body.Faces(1)  # igQueryAll = 1
        return faces.Item(face_index + 1)

    @staticmethod
    def _invalid(param_name: str, value: str, valid: list) -> dict:
        """Return a standard validation-error dict."""
        return {"error": (f"Invalid {param_name} '{value}'. Must be one of: {valid}")}

    # ------------------------------------------------------------------
    # Study management
    # ------------------------------------------------------------------

    def create_study(self, name: str = "Study1") -> dict[str, Any]:
        """Create a new generative design study.

        Args:
            name: Name for the study.

        Returns:
            Dict with status or error.

        Note:
            Generative design studies may require an initial manual GUI
            bootstrap in some Solid Edge versions.  If COM creation
            fails, the error message will indicate the issue.
        """
        try:
            studies = self._get_studies()
            study = studies.Add(name)
            if study is None:
                return {
                    "error": "Study creation failed: COM returned None",
                    "hint": (
                        "Generative design studies may require the "
                        "first study to be created manually via "
                        "the Solid Edge GUI."
                    ),
                }
            return {
                "status": "created",
                "type": "generative_study",
                "name": name,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    def list_studies(self) -> dict[str, Any]:
        """List all generative design studies in the active document.

        Returns:
            Dict with study count and list of study names/indices.
        """
        try:
            studies = self._get_studies()
            count = studies.Count
            study_list = []
            for i in range(1, count + 1):
                study = studies.Item(i)
                study_list.append(
                    {
                        "index": i - 1,
                        "name": study.Name,
                    }
                )
            return {
                "status": "success",
                "count": count,
                "studies": study_list,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    def get_study_info(self, study_index: int = 0) -> dict[str, Any]:
        """Query properties of a generative design study.

        Args:
            study_index: 0-based index of the study.

        Returns:
            Dict with study properties or error.
        """
        try:
            study = self._get_study(study_index)
            info: dict[str, Any] = {
                "status": "success",
                "index": study_index,
                "name": study.Name,
            }
            # Read properties that are commonly available
            for prop in [
                "OptimizationType",
                "MassReductionPercentage",
                "FactorOfSafety",
                "IsSolved",
                "IsReadyForSolve",
                "Status",
            ]:
                with contextlib.suppress(Exception):
                    info[prop] = getattr(study, prop)
            return info
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    def delete_study(self, study_index: int = 0) -> dict[str, Any]:
        """Delete a generative design study.

        Args:
            study_index: 0-based index of the study to delete.
        """
        try:
            study = self._get_study(study_index)
            name = study.Name
            study.Delete()
            return {
                "status": "deleted",
                "type": "generative_study",
                "name": name,
                "index": study_index,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    # ------------------------------------------------------------------
    # Load cases
    # ------------------------------------------------------------------

    def add_load_case(self, study_index: int = 0, name: str = "LoadCase1") -> dict[str, Any]:
        """Add a load case to a generative design study.

        Args:
            study_index: 0-based index of the study.
            name: Name for the load case.
        """
        try:
            study = self._get_study(study_index)
            load_cases = study.GenerativeLoadCases
            load_case = load_cases.Add(name)
            if load_case is None:
                return {"error": "Load case creation failed: COM returned None"}
            return {
                "status": "created",
                "type": "generative_load_case",
                "name": name,
                "study_index": study_index,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    # ------------------------------------------------------------------
    # Loads
    # ------------------------------------------------------------------

    def add_load(
        self,
        study_index: int = 0,
        load_case_index: int = 0,
        load_type: str = "force",
        magnitude: float = 100.0,
        direction_x: float = 0.0,
        direction_y: float = 0.0,
        direction_z: float = -1.0,
        face_index: int = 0,
    ) -> dict[str, Any]:
        """Add a force, pressure, or torque load to a load case.

        Args:
            study_index: 0-based index of the study.
            load_case_index: 0-based index of the load case.
            load_type: One of 'force', 'pressure', 'torque'.
            magnitude: Load magnitude (N / Pa / N*m).
            direction_x: X component of load direction vector.
            direction_y: Y component of load direction vector.
            direction_z: Z component of load direction vector.
            face_index: 0-based index of the face to apply load to.
        """
        try:
            load_type_map = {
                "force": _GLT.seGenerativeDesignForceLoad,
                "pressure": _GLT.seGenerativeDesignPressureLoad,
                "torque": _GLT.seGenerativeDesignTorqueLoad,
            }
            if load_type not in load_type_map:
                return self._invalid("load_type", load_type, list(load_type_map))

            study = self._get_study(study_index)
            load_cases = study.GenerativeLoadCases
            load_case = load_cases.Item(load_case_index + 1)
            loads = load_case.GenerativeLoads

            face = self._get_face(face_index)

            load_obj = loads.Add(face, load_type_map[load_type])
            if load_obj is None:
                return {"error": "Load creation failed: COM returned None"}

            load_obj.Magnitude = magnitude
            load_obj.DirectionType = _GDT.seGenerativeDesignDirectionTypeByXYZComponents
            load_obj.DirectionX = direction_x
            load_obj.DirectionY = direction_y
            load_obj.DirectionZ = direction_z

            return {
                "status": "created",
                "type": "generative_load",
                "load_type": load_type,
                "magnitude": magnitude,
                "direction": [direction_x, direction_y, direction_z],
                "study_index": study_index,
                "load_case_index": load_case_index,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    # ------------------------------------------------------------------
    # Constraints
    # ------------------------------------------------------------------

    def add_constraint(
        self,
        study_index: int = 0,
        constraint_type: str = "fixed",
        face_index: int = 0,
        displacement_x: float = 0.0,
        displacement_y: float = 0.0,
        displacement_z: float = 0.0,
    ) -> dict[str, Any]:
        """Add a fixed, pinned, or displacement constraint to a study.

        Args:
            study_index: 0-based index of the study.
            constraint_type: 'fixed', 'pinned', 'displacement',
                             or 'max_displacement'.
            face_index: 0-based face index to constrain.
            displacement_x: X displacement (displacement types, meters).
            displacement_y: Y displacement (displacement types, meters).
            displacement_z: Z displacement (displacement types, meters).
        """
        try:
            ct_map = {
                "fixed": _GCT.seGenerativeDesignFixedConstraint,
                "pinned": _GCT.seGenerativeDesignPinnedConstraint,
                "displacement": (_GCT.seGenerativeDesignDisplacementConstraint),
                "max_displacement": (_GCT.seGenerativeDesignMaximumDisplacementConstraint),
            }
            if constraint_type not in ct_map:
                return self._invalid(
                    "constraint_type",
                    constraint_type,
                    list(ct_map),
                )

            study = self._get_study(study_index)
            constraints = study.GenerativeConstraints
            face = self._get_face(face_index)

            constraint = constraints.Add(face, ct_map[constraint_type])
            if constraint is None:
                return {"error": "Constraint creation failed: COM returned None"}

            if constraint_type in ("displacement", "max_displacement"):
                constraint.DisplacementX = displacement_x
                constraint.DisplacementY = displacement_y
                constraint.DisplacementZ = displacement_z

            return {
                "status": "created",
                "type": "generative_constraint",
                "constraint_type": constraint_type,
                "face_index": face_index,
                "study_index": study_index,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    # ------------------------------------------------------------------
    # Preserve regions
    # ------------------------------------------------------------------

    def add_preserve_region(self, study_index: int = 0, face_index: int = 0) -> dict[str, Any]:
        """Add a preserve (keep-out) region to a generative study.

        Preserve regions mark geometry that must not be modified
        during optimization.

        Args:
            study_index: 0-based index of the study.
            face_index: 0-based index of the face to preserve.
        """
        try:
            study = self._get_study(study_index)
            preserve_regions = study.GenerativePreserveRegions
            face = self._get_face(face_index)

            region = preserve_regions.Add(face)
            if region is None:
                return {"error": "Preserve region creation failed: COM returned None"}

            return {
                "status": "created",
                "type": "generative_preserve_region",
                "face_index": face_index,
                "study_index": study_index,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    # ------------------------------------------------------------------
    # Global settings: gravity
    # ------------------------------------------------------------------

    def set_gravity(
        self,
        study_index: int = 0,
        enabled: bool = True,
        magnitude: float = 9.80665,
        direction_x: float = 0.0,
        direction_y: float = 0.0,
        direction_z: float = -1.0,
    ) -> dict[str, Any]:
        """Set the global gravity load for a generative study.

        Args:
            study_index: 0-based index of the study.
            enabled: Whether gravity is enabled.
            magnitude: Gravity magnitude in m/s^2 (default: 9.80665).
            direction_x: X component of gravity direction.
            direction_y: Y component of gravity direction.
            direction_z: Z component (default: -1 = downward).
        """
        try:
            study = self._get_study(study_index)
            gravity = study.GenerativeGlobalGravityLoad

            gravity.Enabled = enabled
            gravity.Magnitude = magnitude
            gravity.DirectionX = direction_x
            gravity.DirectionY = direction_y
            gravity.DirectionZ = direction_z

            return {
                "status": "set",
                "type": "generative_gravity",
                "enabled": enabled,
                "magnitude": magnitude,
                "direction": [direction_x, direction_y, direction_z],
                "study_index": study_index,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    # ------------------------------------------------------------------
    # Global settings: planar symmetry
    # ------------------------------------------------------------------

    def set_symmetry(
        self,
        study_index: int = 0,
        symmetry_type: str = "half",
        plane_index: int = 1,
    ) -> dict[str, Any]:
        """Set planar symmetry constraint for a generative study.

        Args:
            study_index: 0-based index of the study.
            symmetry_type: One of 'half', 'quarter', 'one_eighth'.
            plane_index: 1-based reference plane index.
        """
        try:
            sym_map = {
                "half": _GPST.seGenerativePlanarSymmetryTypeHalf,
                "quarter": _GPST.seGenerativePlanarSymmetryTypeQuarter,
                "one_eighth": (_GPST.seGenerativePlanarSymmetryTypeOneEighth),
            }
            if symmetry_type not in sym_map:
                return self._invalid(
                    "symmetry_type",
                    symmetry_type,
                    list(sym_map),
                )

            study = self._get_study(study_index)
            symmetry = study.GenerativeGlobalPlanarSymmetry

            symmetry.SymmetryType = sym_map[symmetry_type]

            # Set the reference plane for the symmetry
            doc = self.doc_manager.get_active_document()
            ref_planes = doc.RefPlanes
            plane = ref_planes.Item(plane_index)
            symmetry.ReferencePlane = plane

            return {
                "status": "set",
                "type": "generative_symmetry",
                "symmetry_type": symmetry_type,
                "plane_index": plane_index,
                "study_index": study_index,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    # ------------------------------------------------------------------
    # Manufacturing constraints
    # ------------------------------------------------------------------

    def set_manufacturing(
        self,
        study_index: int = 0,
        extrusion_axis: str = "none",
        extrusion_direction: str = "both",
        overhang_draft_angle: float = 0.0,
        overhang_draft_direction: str = "none",
    ) -> dict[str, Any]:
        """Set manufacturing constraints for a generative study.

        Args:
            study_index: 0-based index of the study.
            extrusion_axis: 'none', 'x', 'y', or 'z'.
            extrusion_direction: 'positive', 'negative', or 'both'.
            overhang_draft_angle: Draft angle in degrees.
            overhang_draft_direction: 'none', 'x', 'y', or 'z'.
        """
        try:
            axis_map = {
                "none": _GMEA.seGenerativeMaterialExtrusionAxisConstantsNone,
                "x": _GMEA.seGenerativeMaterialExtrusionAxisConstantsX,
                "y": _GMEA.seGenerativeMaterialExtrusionAxisConstantsY,
                "z": _GMEA.seGenerativeMaterialExtrusionAxisConstantsZ,
            }
            dir_map = {
                "positive": _GMED.seGenerativeMaterialExtrusionDirectionConstantsPositive,
                "negative": _GMED.seGenerativeMaterialExtrusionDirectionConstantsNegative,
                "both": _GMED.seGenerativeMaterialExtrusionDirectionConstantsBoth,
            }
            oh_map = {
                "none": _GODAD.seGenerativeOverhangDraftAngleDirectionConstantsNone,
                "x": _GODAD.seGenerativeOverhangDraftAngleDirectionConstantsX,
                "y": _GODAD.seGenerativeOverhangDraftAngleDirectionConstantsY,
                "z": _GODAD.seGenerativeOverhangDraftAngleDirectionConstantsZ,
            }

            if extrusion_axis not in axis_map:
                return self._invalid(
                    "extrusion_axis",
                    extrusion_axis,
                    list(axis_map),
                )
            if extrusion_direction not in dir_map:
                return self._invalid(
                    "extrusion_direction",
                    extrusion_direction,
                    list(dir_map),
                )
            if overhang_draft_direction not in oh_map:
                return self._invalid(
                    "overhang_draft_direction",
                    overhang_draft_direction,
                    list(oh_map),
                )

            study = self._get_study(study_index)

            study.MaterialExtrusionAxis = axis_map[extrusion_axis]
            study.MaterialExtrusionDirection = dir_map[extrusion_direction]
            study.OverhangDraftAngle = math.radians(overhang_draft_angle)
            study.OverhangDraftAngleDirection = oh_map[overhang_draft_direction]

            return {
                "status": "set",
                "type": "generative_manufacturing",
                "extrusion_axis": extrusion_axis,
                "extrusion_direction": extrusion_direction,
                "overhang_draft_angle_deg": overhang_draft_angle,
                "overhang_draft_direction": overhang_draft_direction,
                "study_index": study_index,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    # ------------------------------------------------------------------
    # Optimization target
    # ------------------------------------------------------------------

    def set_optimization_target(
        self,
        study_index: int = 0,
        optimization_type: str = "reduce_mass",
        value: float = 50.0,
    ) -> dict[str, Any]:
        """Set the optimization target for a generative study.

        Args:
            study_index: 0-based index of the study.
            optimization_type: 'reduce_mass' or 'factor_of_safety'.
            value: Percentage (0-100) or target safety factor.
        """
        try:
            opt_map = {
                "reduce_mass": (_GSOT.seGenerativeStudyOptimizationTypeReduceMassByPercentage),
                "factor_of_safety": (_GSOT.seGenerativeStudyOptimizationTypeFactorOfSafety),
            }
            if optimization_type not in opt_map:
                return self._invalid(
                    "optimization_type",
                    optimization_type,
                    list(opt_map),
                )

            study = self._get_study(study_index)
            study.OptimizationType = opt_map[optimization_type]

            if optimization_type == "reduce_mass":
                study.MassReductionPercentage = value
            else:
                study.FactorOfSafety = value

            return {
                "status": "set",
                "type": "generative_optimization_target",
                "optimization_type": optimization_type,
                "value": value,
                "study_index": study_index,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    # ------------------------------------------------------------------
    # Solve
    # ------------------------------------------------------------------

    def solve_study(self, study_index: int = 0) -> dict[str, Any]:
        """Run the generative design solver for a study.

        Args:
            study_index: 0-based index of the study.

        Note:
            The solver may take significant time depending on model
            complexity.
        """
        try:
            study = self._get_study(study_index)

            # Check readiness before solving
            try:
                ready = study.IsReadyForSolve
                if not ready:
                    reason_info: dict[str, Any] = {}
                    with contextlib.suppress(Exception):
                        reason_info["reason"] = study.NotReadyForSolveReason
                    return {
                        "error": "Study is not ready to solve",
                        "study_index": study_index,
                        **reason_info,
                    }
            except Exception:
                # IsReadyForSolve may not be available; try anyway
                pass

            study.Solve()
            return {
                "status": "solved",
                "type": "generative_study",
                "study_index": study_index,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    # ------------------------------------------------------------------
    # Results
    # ------------------------------------------------------------------

    def get_results(self, study_index: int = 0) -> dict[str, Any]:
        """Query results after solving a generative study.

        Args:
            study_index: 0-based index of the study.

        Returns:
            Dict with available result properties (mass reduction,
            factor of safety, convergence, etc.).
        """
        try:
            study = self._get_study(study_index)
            results: dict[str, Any] = {
                "status": "success",
                "study_index": study_index,
            }
            for prop in [
                "IsSolved",
                "OptimizationType",
                "MassReductionPercentage",
                "FactorOfSafety",
                "ResultMass",
                "OriginalMass",
                "ResultVolume",
                "OriginalVolume",
                "ResultMaxStress",
                "ResultMaxDisplacement",
            ]:
                with contextlib.suppress(Exception):
                    results[prop] = getattr(study, prop)
            return results
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}

    # ------------------------------------------------------------------
    # Material
    # ------------------------------------------------------------------

    def set_material(
        self,
        study_index: int = 0,
        material_name: str = "Steel",
    ) -> dict[str, Any]:
        """Set the material for a generative design study.

        Args:
            study_index: 0-based index of the study.
            material_name: Material name from the Solid Edge library
                           (e.g. 'Steel', 'Aluminum', 'Titanium').
        """
        try:
            study = self._get_study(study_index)
            study.Material = material_name
            return {
                "status": "set",
                "type": "generative_material",
                "material_name": material_name,
                "study_index": study_index,
            }
        except Exception as e:
            return {"error": str(e), "traceback": traceback.format_exc()}
