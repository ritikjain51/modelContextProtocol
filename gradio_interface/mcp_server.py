# Gradio MCP Server
"""
Main MCP server for Gradio interfaces with MCP integration.
"""
import os
from mcp.server.fastmcp import FastMCP
from .ui.letter_counter import letter_counter


def create_server(name="GradioMCP"):
    """Create and configure the MCP server instance for Gradio tools."""
    mcp = FastMCP(name)
    
    @mcp.tool()
    def count_letters(text: str, letter: str) -> int:
        """
        Count how many times a letter appears in text.
        
        Args:
            text: The text to search in
            letter: The letter to count
            
        Returns:
            The count of occurrences
        """
        return letter_counter(text, letter)
    
    return mcp


if __name__ == "__main__":
    # Set Gradio MCP server environment variable
    os.environ["GRADIO_MCP_SERVER"] = "true"
    
    # Create and start the server
    mcp = create_server()
    mcp.run()
