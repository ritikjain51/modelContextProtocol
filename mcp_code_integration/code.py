# from smolagents import ToolCollection, CodeAgent
# from mcp.client.stdio import StdioServerParameters

# server_parameters = StdioServerParameters(command="uv", args=["run", "../hello-world/weather.py"])

# with ToolCollection.from_mcp(
#     server_parameters, trust_remote_code=True
# ) as tool_colls:

#     print("\n".join(f"{t.name}: {t.description}" for t in tool_colls.tools))


from smolagents.mcp_client import MCPClient

with MCPClient(
    {"url": "https://abidlabs-mcp-tools.hf.space/gradio_api/mcp/sse"}
) as tools:
    # Tools from the remote server are available
    print("\n".join(f"{t.name}: {t.description}" for t in tools))