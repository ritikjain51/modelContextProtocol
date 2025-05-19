# Greeting Tools
"""
Provides greeting-related tools and resources for the MCP server.
"""
from mcp.server.fastmcp import FastMCP


def register_greeting_tools(mcp: FastMCP):
    """Register greeting tools with the MCP server."""
    
    @mcp.tool()
    def greet(name: str) -> str:
        """Generate a greeting for the given name."""
        return f"Hello, {name}!"
    
    @mcp.resource("greeting://{name}")
    def get_greeting(name: str) -> str:
        """Get a personalized greeting."""
        return f"Hello, {name}!"
    
    @mcp.prompt("greeting_prompt")
    def greeting_prompt(name: str) -> str:
        """Create a greeting prompt."""
        return f"""You are greeting {name}. Please provide a warm welcome message."""
