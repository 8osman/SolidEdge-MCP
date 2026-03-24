"""Solid Edge MCP Server - AI-assisted CAD automation via COM."""
from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("solidedge-mcp")
except PackageNotFoundError:
    __version__ = "0.1.0"
