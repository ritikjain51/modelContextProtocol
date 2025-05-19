# Model Context Protocol (MCP) Project
"""
This is a reorganized codebase showcasing Model Context Protocol (MCP) implementations.
"""

import os
import sys

# Add the current directory to the path so modules can be imported
sys.path.insert(0, os.path.abspath("."))


def main():
    """Main entry point for the MCP project."""
    print("Model Context Protocol (MCP) Project")
    print("===================================")
    print("")
    print("Available modules:")
    print("1. hello_world - Basic MCP server with simple tools")
    print("2. gradio_interface - Gradio integration with MCP")
    print("3. code_integration - Code integration with MCP clients and agents")
    print("4. e2e_mcp - End-to-End MCP implementations")
    print("")
    print("To run a specific module, use:")
    print("python -m <module_name>.server")
    print("")
    print("For example:")
    print("python -m hello_world.server")


if __name__ == "__main__":
    main()
