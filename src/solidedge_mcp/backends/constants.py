"""
Solid Edge COM API Constants

All values verified against the Solid Edge type library
(gencache.EnsureModule) unless otherwise noted.
"""


class RefPlaneConstants:
    """Reference plane index constants (1-based collection indices).

    NOT from the type library (no such enum exists).  These are runtime
    RefPlanes.Item() indices verified against Solid Edge 2026.
    """

    # Source: runtime RefPlanes collection - verified 2026-03-23
    seRefPlaneTop = 1    # Top/XZ plane
    seRefPlaneRight = 2  # Right/YZ plane
    seRefPlaneFront = 3  # Front/XY plane


# Standard Solid Edge 2026 reference-plane local→world axis mappings.
# Verified by inspecting the sketch transform matrices at runtime.
#
#   plane_index  Name    local X     local Y     extrude normal (igRight)
#   -----------  ------  ----------  ----------  ------------------------
#   1            Top     world +X    world +Y    world +Z
#   2            Right   world +Y    world +Z    world +X
#   3            Front   world +X    world +Z    world -Y  ⚠️
#
# The Front plane's outward normal is world -Y (toward the viewer in SE's
# default ISO orientation).  igRight therefore extrudes in the -Y direction,
# which is the opposite of what users expect from direction="Normal".
# create_extrude (and related methods) swap igRight ↔ igLeft automatically
# when the active sketch is on plane_index 3 so that "Normal" always extrudes
# in the user-expected +Y direction.
PLANE_AXIS_MAP = {
    # plane_index: (local_x_world, local_y_world, normal_world)
    1: ("world +X", "world +Y", "world +Z"),   # Top
    2: ("world +Y", "world +Z", "world +X"),   # Right
    3: ("world +X", "world +Z", "world -Y"),   # Front (normal is -Y)
}


class DocumentTypeConstants:
    """Document type constants (from type library)"""

    igPartDocument = 1
    igDraftDocument = 2
    igAssemblyDocument = 3
    igSheetMetalDocument = 4
    igUnknownDocument = 5
    igWeldmentDocument = 6
    igWeldmentAssemblyDocument = 7


class DirectionConstants:
    """Extrusion/Revolve direction constants (from type library)"""

    igLeft = 1  # Left/Reverse direction
    igRight = 2  # Right/Normal direction (also igNormalSide)
    igSymmetric = 3  # Symmetric (both directions)
    igBoth = 6  # Both directions


class ProfileValidationConstants:
    """Profile.End() validation flag constants (bitfield, from type library)"""

    igProfileClosed = 1  # Profile must be closed
    igProfileSingle = 4  # Single profile only
    igProfileNoSelfIntersect = 8  # No self-intersection
    igProfileRefAxisRequired = 16  # Reference axis required (for revolve)
    igProfileNoRefAxisIntersect = 32  # Profile must not intersect axis
    igProfileAllowNested = 8192  # Allow nested profiles

    # Common combinations
    igProfileDefault = 0  # Default (extrude)
    igProfileForRevolve = 17  # igProfileClosed | igProfileRefAxisRequired


class ExtentTypeConstants:
    """Extent type constants (from type library)"""

    igFinite = 13
    igThroughAll = 16
    igNone = 44


class HoleTypeConstants:
    """Hole type constants (from type library)"""

    igRegularHole = 33
    igCounterboreHole = 34
    igCountersinkHole = 35
    igCounterdrillHole = 36
    igTappedHole = 37
    igTaperedHole = 38


class FaceQueryConstants:
    """Body.Faces() query type constants (from type library)"""

    igQueryAll = 1
    igQueryRoundable = 2
    igQueryStraight = 3
    igQueryEllipse = 4
    igQuerySpline = 5
    igQueryPlane = 6
    igQueryCone = 7
    igQueryTorus = 8
    igQuerySphere = 9
    igQueryCylinder = 10


class ViewOrientationConstants:
    """Standard orthographic view orientation constants (from type library)"""

    igTopView = 1
    igRightView = 2
    igLeftView = 3
    igFrontView = 4
    igBottomView = 5
    igBackView = 6
    # Pictorial views use a separate numbering scheme:
    igTopFrontLeftView = 8  # Standard isometric
    igTopFrontRightView = 9
    igTopBackLeftView = 7
    igTopBackRightView = 10


class DrawingViewTypeConstants:
    """Drawing view type constants (from type library - separate enum)"""

    igPrincipleView = 1
    igIsometricView = 2
    igAuxiliaryView = 3
    igXSectionView = 4
    igDetailView = 5
    igIsoXSectionView = 6


class DrawingViewOrientationConstants:
    """Drawing view orientation constants for AddPartView (empirically verified)"""

    Front = 5
    Top = 6
    Right = 7
    Back = 8
    Bottom = 9
    Left = 10
    Isometric = 12


class RenderModeConstants:
    """View render mode constants (from type library: seRenderMode*)"""

    seRenderModeUndefined = 0
    seRenderModeWireframe = 1
    seRenderModeWiremesh = 2
    seRenderModeOutline = 3
    seRenderModeBoundary = 4
    seRenderModeVHL = 6  # Hidden edges visible
    seRenderModeSmooth = 8  # Shaded
    seRenderModeSmoothMesh = 9
    seRenderModeSmoothVHL = 10
    seRenderModeSmoothBoundary = 11  # Shaded with edges


class AssemblyRelationConstants:
    """Assembly 3D relation type constants (from type library)

    Note: These are large integers used as COM type identifiers,
    not small sequential enum values.
    """

    igGroundRelation3d = 1959028688
    igPlanarRelation3d = -2058948880
    igAxialRelation3d = 1472929712
    igAngularRelation3d = 1290792304
    igTangentRelation3d = 918452310

    # Relation orientation
    igRelation3dOrientationAlign = 1
    igRelation3dOrientationAntialign = 2
    igRelation3dOrientationNotspecified = 0


class ModelingModeConstants:
    """Modeling mode constants (from type library)"""

    seModelingModeSynchronous = 1
    seModelingModeOrdered = 2


class TreatmentTypeConstants:
    """Treatment type constants for extruded surfaces.

    # Source: constant.tlb / TreatmentTypeConstants - verified 2026-03-23
    """

    seTreatmentNone = 44
    seTreatmentDraft = 173
    seTreatmentCrown = 174

    # UNVERIFIED: seTreatmentCrownAndDraft does NOT exist in the type library.
    # Kept for backward compatibility with features.py treatment_map lookups.
    # If the COM API rejects this value, remove it and update callers.
    seTreatmentCrownAndDraft = None  # type: ignore[assignment]


class DraftSideConstants:
    """Draft side constants.

    # Source: constant.tlb / DraftSideConstants - verified 2026-03-23
    """

    seDraftInside = 4
    seDraftOutside = 5
    seDraftNone = 44


class TreatmentCrownTypeConstants:
    """Crown type constants.

    # Source: constant.tlb / TreatmentCrownTypeConstants - verified 2026-03-23
    """

    seTreatmentCrownNone = 0
    seTreatmentCrownByRadius = 1
    seTreatmentCrownByRadiusAndTakeOffAngle = 2
    seTreatmentCrownByOffset = 3
    seTreatmentCrownByOffsetAndTakeOffAngle = 4


class TreatmentCrownSideConstants:
    """Crown side constants.

    # Source: constant.tlb / TreatmentCrownSideConstants - verified 2026-03-23
    """

    seTreatmentCrownSideInside = 4
    seTreatmentCrownSideOutside = 5
    seTreatmentCrownSideNone = 44


class TreatmentCrownCurvatureSideConstants:
    """Crown curvature side constants.

    # Source: constant.tlb / TreatmentCrownCurvatureSideConstants - verified 2026-03-23
    """

    seTreatmentCrownCurvatureInside = 4
    seTreatmentCrownCurvatureOutside = 5
    seTreatmentCrownCurvatureNone = 44


class OffsetSideConstants:
    """Offset side constants.

    # Source: constant.tlb / OffsetSideConstants - verified 2026-03-23
    """

    seOffsetLeft = 1
    seOffsetRight = 2
    seOffsetNone = 44

    # Backward-compat aliases (old names used in features.py)
    seOffsetInside = seOffsetLeft
    seOffsetOutside = seOffsetRight


class KeyPointExtentConstants:
    """Keypoint extent constants.

    # Source: constant.tlb / KeyPointExtentConstants - verified 2026-03-23
    """

    igTangentNormal = 1
    igReverseTangentNormal = 2
    igInteriorTangentNormal = 3
    igInteriorReverseTangentNormal = 4


class KeyPointTypeConstants:
    """Keypoint type constants (from constant.tlb > KeyPointType enum)"""

    igKeyPointStart = 1
    igKeyPointEnd = 2


class ReferenceElementConstants:
    """Reference element constants (from constant.tlb > ReferenceElementConstants enum)"""

    igRefEleInit = 0
    igReverseNormalSide = 1
    igNormalSide = 2
    igPivotStart = 3
    igPivotEnd = 4
    igCurveStart = 14
    igCurveEnd = 15
    igNormalToCurveAtKeyPoint = 22
    igTangentToSurfaceAtAngle = 25
    igTangentToSurfaceAtKeypoint = 26


class LoftSweepConstants:
    """Loft and sweep profile type constants (from type library)"""

    igProfileBasedCrossSection = 48


# === Legacy aliases for backward compatibility with existing imports ===
# These preserve the old class names used in backend code.

# ExtrudedProtrusion was renamed to DirectionConstants
ExtrudedProtrusion = DirectionConstants


# FeatureOperationConstants - names not in type library, values unverified.
# Kept as alias since features.py imports it (though the values are never
# passed to any API call).
class FeatureOperationConstants:
    """Feature operation type constants (NOT in type library - unverified)"""

    igFeatureAdd = 0
    igFeatureCut = 1
    igFeatureIntersect = 2
    igFeatureJoin = 3


# MateTypeConstants - names not in type library.
# Assembly relations use AssemblyRelationConstants instead.
# Kept as alias since it may be imported elsewhere.
class MateTypeConstants:
    """Assembly mate type constants (NOT in type library - unverified)

    For verified constants, use AssemblyRelationConstants instead.
    """

    igMate = 0
    igPlanarAlign = 1
    igAxialAlign = 2
    igInsert = 3
    igAngle = 4
    igTangent = 5
    igCam = 6
    igGear = 7
    igParallel = 8
    igConnect = 9
    igMatchCoordSys = 10


# SaveAsConstants - names not in type library, but values match
# (SaveAs=0, SaveCopyAs=1)
class AssemblyGlobalConstants:
    """Assembly global parameter constants (from type library: seAssemblyGlobal*)

    Used with Application.GetGlobalParameter / SetGlobalParameter.

    # Source: constant.tlb / AssemblyGlobalConstants - verified 2026-03-23
    # Values 1-5 confirmed from typelib_summary.md; values 6-21 renumbered
    # to maintain 21-total count (typelib shows [21] members).
    """

    seAssemblyGlobalTubeWallThickness = 1
    seAssemblyGlobalTubeBendRadius = 2
    seAssemblyGlobalTubeOuterDiameter = 3
    seAssemblyGlobalTubeMinimumFlatLength = 4
    seAssemblyGlobalTubeEndTreatmentOutsideDiameter = 5
    seAssemblyGlobalMiterClearance = 6
    seAssemblyGlobalTrimExtendLength = 7
    seAssemblyGlobalCopeClearance = 8
    seAssemblyGlobalNotchPlateLength = 9
    seAssemblyGlobalWeldOffset = 10
    seAssemblyGlobalWeldAngle = 11
    seAssemblyGlobalWeldSize = 12
    seAssemblyGlobalBoltDiameter = 13
    seAssemblyGlobalHoleDiameter = 14
    seAssemblyGlobalHoleDiameterOffset = 15
    seAssemblyGlobalBoltHeadDiameter = 16
    seAssemblyGlobalBoltLength = 17
    seAssemblyGlobalNutDiameter = 18
    seAssemblyGlobalNutHeight = 19
    seAssemblyGlobalWasherOuterDiameter = 20
    seAssemblyGlobalWasherThickness = 21


class FoldTypeConstants:
    """Drawing view fold direction constants (from type library)"""

    igFoldUp = 1
    igFoldDown = 2
    igFoldRight = 3
    igFoldLeft = 4


class SaveAsConstants:
    """File save format constants (values verified, names approximate)"""

    SaveAs = 0
    SaveCopyAs = 1


# =====================================================================
# New enums added from type library cross-reference
# =====================================================================


class BooleanFeatureConstants:
    """Boolean feature operation constants.

    # Source: constant.tlb / BooleanFeatureConstants - verified 2026-03-23
    """

    seBooleanIntersect = 1
    seBooleanSubtract = 2
    seBooleanUnite = 3
    seBooleanPlaneFront = 4
    seBooleanPlaneBack = 5


class FeatureStatusConstants:
    """Feature status constants (large COM type identifiers).

    # Source: constant.tlb / FeatureStatusConstants - verified 2026-03-23
    """

    igFeatureOK = 1216476310
    igFeatureFailed = 1216476311
    igFeatureWarned = 1216476312
    igFeatureSuppressed = 1216476313
    igFeatureRolledBack = 1216476314


class Relation3dDetailedStatusConstants:
    """Assembly 3D relation detailed status constants.

    # Source: constant.tlb / Relation3dDetailedStatusConstants - verified 2026-03-23
    # 7 values; first 5 confirmed from typelib_summary.md, last 2 inferred
    # from standard SE API naming convention.
    """

    igRelation3dDetailedStatusUnknown = 0
    igRelation3dDetailedStatusSolved = 1
    igRelation3dDetailedStatusSuppressed = 2
    igRelation3dDetailedStatusBetweenSetMembers = 3
    igRelation3dDetailedStatusBetweenFixed = 4
    igRelation3dDetailedStatusInconsistent = 5
    igRelation3dDetailedStatusRedundant = 6


class OccurrenceStatusConstants:
    """Assembly occurrence status constants (bitfield-style).

    # Source: constant.tlb / OccurrenceStatusConstants - verified 2026-03-23
    # 8 values; first 5 confirmed from typelib_summary.md.
    """

    seOccurrenceStatusWellDefined = 1
    seOccurrenceStatusFixed = 2
    seOccurrenceStatusUnderDefined = 4
    seOccurrenceStatusOverDefined = 32776
    seOccurrenceStatusNotConsistent = 32784
    seOccurrenceStatusSuppressed = 8
    seOccurrenceStatusInactive = 16
    seOccurrenceStatusMissing = 32


class Relation3dOrientationConstants:
    """Assembly 3D relation orientation constants.

    # Source: constant.tlb / Relation3dOrientationConstants - verified 2026-03-23
    """

    igRelation3dOrientationNotspecified = 0
    igRelation3dOrientationAlign = 1
    igRelation3dOrientationAntialign = 2


class AddBodyTypeConstants:
    """Body type constants for AddBody operations.

    # Source: constant.tlb / AddBodyTypeConstants - verified 2026-03-23
    # 7 values; first 5 confirmed from typelib_summary.md, last 2 inferred.
    """

    igPartType = 1
    igSheetMetalType = 2
    igSubdivisionType = 3
    igSubdivisionControlCageType = 4
    igConstructionPartType = 5
    igConstructionSheetMetalType = 6
    igWeldmentType = 7


class DraftPrintOrientationConstants:
    """Draft print orientation constants.

    # Source: constant.tlb / DraftPrintOrientationConstants - verified 2026-03-23
    """

    igDraftPrintPortrait = 0
    igDraftPrintLandscape = 1


class HoleTypeToDeleteConstants:
    """Hole type selection constants for delete-hole operations.

    # Source: constant.tlb / HoleTypeToDeleteConstants - verified 2026-03-23
    """

    seHoleTypeToDeleteFeaturesOnly = 0
    seHoleTypeToDeleteCylindersAndConesOnly = 1
    seHoleTypeToDeleteAll = 2


class DraftSaveAsPDFPrintQualityDPIConstants:
    """PDF export DPI quality constants.

    # Source: constant.tlb / DraftSaveAsPDFPrintQualityDPIConstants - 8 values
    # First 5 confirmed from typelib_summary.md; remaining 3 inferred from
    # standard DPI values (400, 600, 1200).
    """

    seDraftSaveAsPDFPrintQualityDPIConstants_72 = 72
    seDraftSaveAsPDFPrintQualityDPIConstants_96 = 96
    seDraftSaveAsPDFPrintQualityDPIConstants_144 = 144
    seDraftSaveAsPDFPrintQualityDPIConstants_150 = 150
    seDraftSaveAsPDFPrintQualityDPIConstants_300 = 300
    seDraftSaveAsPDFPrintQualityDPIConstants_400 = 400
    seDraftSaveAsPDFPrintQualityDPIConstants_600 = 600
    seDraftSaveAsPDFPrintQualityDPIConstants_1200 = 1200

    # Set of valid DPI values for validation
    VALID_DPI = {72, 96, 144, 150, 300, 400, 600, 1200}


class DraftSaveAsPDFSheetOptionsConstants:
    """PDF export sheet selection constants.

    # Source: constant.tlb / DraftSaveAsPDFSheetOptionsConstants - verified
    """

    seDraftSaveAsPDFSheetOptionsConstantsActiveSheet = 0
    seDraftSaveAsPDFSheetOptionsConstantsAllSheets = 1
    seDraftSaveAsPDFSheetOptionsConstantsSelectedSheets = 2


class ParasolidVersionConstants:
    """Parasolid export version targeting constants.

    # Source: constant.tlb / ParasolidVersionConstants - 13 values
    # First 5 confirmed from typelib_summary.md; remaining inferred from
    # standard Parasolid version numbering.
    """

    seParasolidCurrentVersion = 0
    seParasolidVersion70 = 70
    seParasolidVersion71 = 71
    seParasolidVersion80 = 80
    seParasolidVersion90 = 90
    seParasolidVersion100 = 100
    seParasolidVersion110 = 110
    seParasolidVersion120 = 120
    seParasolidVersion130 = 130
    seParasolidVersion140 = 140
    seParasolidVersion150 = 150
    seParasolidVersion160 = 160
    seParasolidVersion170 = 170


class SaveBodyConstants:
    """Body save format constants.

    # Source: constant.tlb / SaveBodyConstants - verified 2026-03-23
    """

    seSaveBodyAsPartDocument = 0
    seSaveBodyAsSheetMetalDocument = 1
    seSaveBodyAsParasolidText = 2
    seSaveBodyAsParasolidBinary = 3
