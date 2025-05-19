# Agent Integration with MCP
"""
Integration of MCP with agent frameworks like SmoLAgents.
"""
from smolagents import ToolCollection, CodeAgent, HfApiModel
from mcp import StdioServerParameters
from smolagents import LiteLLMModel
import os

# model = HfApiModel(api_key=os.environ.get("HF_TOKEN", None))
model = LiteLLMModel(
    model_id = "ollama/deepseek-r1:7b",
    api_key="ollama",
)

server_parameters = StdioServerParameters(
    command="uvx",
    args=["--quiet", "pubmedmcp@0.1.3"],
    env=os.environ.copy(),
)
    
with ToolCollection.from_mcp(server_parameters, trust_remote_code=True) as tool_collection:
    agent = CodeAgent(tools=[*tool_collection.tools], model=model, add_base_tools=True)
    agent.run("What is the medication for hypertension? List the top 3 medications. Only use pubmedmcp tools.")
