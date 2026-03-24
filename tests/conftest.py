"""Shared test fixtures for SolidEdge MCP tests."""
import pytest
from unittest.mock import MagicMock, PropertyMock


@pytest.fixture
def mock_app():
    """Create a mock Solid Edge application."""
    app = MagicMock()
    app.DisplayAlerts = True
    return app


@pytest.fixture
def mock_doc():
    """Create a mock Solid Edge document with standard properties."""
    doc = MagicMock()
    doc.Name = "test_document.par"
    doc.FullName = "C:\\temp\\test_document.par"
    doc.Type = 1  # Part

    # Standard model setup
    model = MagicMock()
    model.Body = MagicMock()
    doc.Models.Item.return_value = model
    doc.Models.Count = 1

    return doc


@pytest.fixture
def mock_connection_manager(mock_app):
    """Create a mock ConnectionManager."""
    from solidedge_mcp.backends.connection import ConnectionManager
    cm = ConnectionManager()
    cm.app = mock_app
    return cm


@pytest.fixture
def mock_doc_manager(mock_connection_manager, mock_doc):
    """Create a mock DocumentManager with an active document."""
    from solidedge_mcp.backends.documents import DocumentManager
    dm = DocumentManager(mock_connection_manager)
    dm.get_active_document = MagicMock(return_value=mock_doc)
    return dm
