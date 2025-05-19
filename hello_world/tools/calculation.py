# Basic Calculation Tools
"""
Provides basic calculation tools for the MCP server.
"""
from mcp.server.fastmcp import FastMCP


def register_calculation_tools(mcp: FastMCP):
    """Register calculation tools with the MCP server."""
    
    @mcp.tool()
    def add(a: int, b: int) -> int:
        """Add two numbers."""
        return a + b
    
    @mcp.tool()
    def subtract(a: int, b: int) -> int:
        """Subtract two numbers."""
        return a - b
    
    @mcp.tool()
    def multiply(a: int, b: int) -> int:
        """Multiply two numbers."""
        return a * b
    
    @mcp.tool()
    def divide(a: float, b: float) -> float:
        """Divide two numbers."""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
