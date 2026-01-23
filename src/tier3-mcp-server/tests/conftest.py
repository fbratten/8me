"""
Pytest configuration for tier3-mcp-server tests.

Directly imports from server.py to avoid package __init__.py issues.
"""

import sys
from pathlib import Path
import importlib.util

# Get the path to server.py
server_path = Path(__file__).parent.parent / "server.py"

# Load server.py directly as a module (bypasses __init__.py)
spec = importlib.util.spec_from_file_location("server", server_path)
server_module = importlib.util.module_from_spec(spec)
sys.modules["server"] = server_module
spec.loader.exec_module(server_module)
