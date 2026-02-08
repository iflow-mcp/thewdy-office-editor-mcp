#!/usr/bin/env python3
"""
Office Editor MCP Server - Main Entry Point
"""

import sys
import os

# 确保可以导入general_server
sys.path.insert(0, os.path.dirname(__file__))

if __name__ == "__main__":
    from general_server import mcp
    mcp.run()