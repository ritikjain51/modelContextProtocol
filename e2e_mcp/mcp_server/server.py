# Main E2E MCP Server
"""
Main MCP server integrating all E2E tools.
"""
from mcp.server.fastmcp import FastMCP
from sentiment_tools import register_sentiment_tool
from file_explorer import register_file_explorer_tools


# def create_server(name="E2EMCP"):
#     """Create and configure the E2E MCP server instance."""
#     mcp = FastMCP(name)
    
#     # Register all tools
#     register_sentiment_tool(mcp)
#     register_file_explorer_tools(mcp)
    
#     return mcp


# if __name__ == "__main__":
#     # Create and start the server
# mcp = create_server()
# mcp.run()

mcp = FastMCP("E2EMCP")

register_file_explorer_tools(mcp)
register_sentiment_tool(mcp)

