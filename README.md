# Model Context Protocol (MCP) Project

This repository contains a structured implementation of Model Context Protocol (MCP) servers and clients.

## Structure

The project is organized into the following modules:

- **hello_world**: Basic MCP server implementations with simple tools
- **gradio_interface**: Integration of Gradio UI with MCP
- **code_integration**: Code integration with MCP clients and agents
- **e2e_mcp**: End-to-End MCP implementations for various use cases

## Setup

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Servers

Each module has its own MCP server implementation. You can run them individually:

```bash
# Run the Hello World MCP server
python -m hello_world.server

# Run the Gradio MCP server
python -m gradio_interface.mcp_server

# Run the E2E MCP server
python -m e2e_mcp.server
```

## MCP Configuration

Each module has its own `mcp.json` file that defines the available servers and their configuration. The root `mcp.json` file provides access to all the main servers.

## Tools and Resources

The MCP servers provide various tools and resources:

- **Hello World**: Basic calculation, greeting, and weather tools
- **Gradio Interface**: Letter counting tool with UI integration
- **E2E MCP**: Sentiment analysis and file explorer tools

## Client Integration

The `code_integration` module demonstrates how to connect to MCP servers from code:

- **Remote Client**: Connect to remote MCP servers
- **Local Client**: Connect to local MCP servers
- **Agent Integration**: Integrate MCP tools with agent frameworks



