#!/usr/bin/env python3
"""
Office Editor MCP Server - Main Entry Point
"""

import sys
import os

def main():
    """Main entry point for the Office Editor MCP Server"""
    from .servers.general_server import mcp
    mcp.run()

if __name__ == "__main__":
    main()