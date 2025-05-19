# MCP Local Client
"""
Client for connecting to local MCP servers via stdio.
"""
from smolagents import ToolCollection
from mcp import StdioServerParameters
import os


def create_local_client(command: str, args: list, env: dict = None):
    """
    Create a client for connecting to a local MCP server.
    
    Args:
        command: The command to start the local MCP server
        args: The arguments to pass to the command
        env: Environment variables to set for the command
        
    Returns:
        A connected MCP client
    """
    if env is None:
        env = os.environ.copy()
    
    server_parameters = StdioServerParameters(
        command=command,
        args=args,
        env=env,
    )
    
    return ToolCollection.from_mcp(server_parameters, trust_remote_code=True)


if __name__ == "__main__":
    # Example: Connect to a local MCP server for the weather tools
    with create_local_client("python", ["../hello_world/server.py"]) as tool_collection:
        print("\n".join(f"{t.name}: {t.description}" for t in tool_collection.tools))
