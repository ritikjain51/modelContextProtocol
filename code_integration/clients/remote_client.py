# MCP Standard Client
"""
Client for connecting to MCP servers via various transport mechanisms.
"""
from smolagents.mcp_client import MCPClient


def create_remote_client(url: str):
    """
    Create a client for connecting to a remote MCP server.
    
    Args:
        url: The URL of the remote MCP server
        
    Returns:
        A connected MCP client
    """
    return MCPClient({"url": url})


def print_available_tools(client):
    """
    Print the available tools from an MCP client.
    
    Args:
        client: The MCP client to query
    """
    print("\n".join(f"{t.name}: {t.description}" for t in client))


if __name__ == "__main__":
    # Example: Connect to a remote MCP server and list available tools
    with create_remote_client("https://abidlabs-mcp-tools.hf.space/gradio_api/mcp/sse") as tools:
        print_available_tools(tools)
