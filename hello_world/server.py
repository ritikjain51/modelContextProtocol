# Main MCP Server for Hello World module
"""
Main entry point for the Hello World MCP server.
"""
from mcp.server.fastmcp import FastMCP
from .tools.calculation import register_calculation_tools
from .tools.greeting import register_greeting_tools
from .tools.weather import register_weather_tools


def create_server(name="HelloWorldMCP"):
    """Create and configure the MCP server instance."""
    mcp = FastMCP(name)
    
    # Register all tools
    register_calculation_tools(mcp)
    register_greeting_tools(mcp)
    register_weather_tools(mcp)
    
    return mcp


if __name__ == "__main__":
    # Create and start the server
    mcp = create_server()
    mcp.run()
