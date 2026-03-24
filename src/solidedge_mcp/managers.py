"""Global manager instances for Solid Edge MCP."""

from solidedge_mcp.backends.assembly import AssemblyManager
from solidedge_mcp.backends.connection import SolidEdgeConnection
from solidedge_mcp.backends.diagnostics import diagnose_document, diagnose_feature
from solidedge_mcp.backends.documents import DocumentManager
from solidedge_mcp.backends.export import ExportManager, ViewModel
from solidedge_mcp.backends.features import FeatureManager
from solidedge_mcp.backends.generative import GenerativeManager
from solidedge_mcp.backends.query import QueryManager
from solidedge_mcp.backends.sketching import SketchManager

# Initialize managers (global state)
connection = SolidEdgeConnection()
doc_manager = DocumentManager(connection)
sketch_manager = SketchManager(doc_manager)
feature_manager = FeatureManager(doc_manager, sketch_manager)
assembly_manager = AssemblyManager(doc_manager, sketch_manager)
query_manager = QueryManager(doc_manager, sketch_manager)
export_manager = ExportManager(doc_manager)
view_manager = ViewModel(doc_manager)
generative_manager = GenerativeManager(doc_manager)

# Clear stale per-document caches whenever open_document / close_document fires
doc_manager.register_doc_change_callback(sketch_manager.clear_accumulated_profiles)
doc_manager.register_doc_change_callback(assembly_manager.clear_doc_caches)

# Re-export diagnostics functions if needed by tools directly
__all__ = [
    "connection",
    "doc_manager",
    "sketch_manager",
    "feature_manager",
    "assembly_manager",
    "query_manager",
    "export_manager",
    "view_manager",
    "generative_manager",
    "diagnose_document",
    "diagnose_feature",
]
