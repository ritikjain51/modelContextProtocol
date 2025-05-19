# Gradio UI with MCP Integration
"""
Main entry point for Gradio UI with MCP integration.
"""
import os
import gradio as gr
from .ui.letter_counter import create_letter_counter_ui


# Set Gradio MCP server environment variable
os.environ["GRADIO_MCP_SERVER"] = "true"

# Create the Gradio interface
demo = create_letter_counter_ui()

if __name__ == "__main__":
    # Launch the Gradio UI with MCP integration
    demo.launch(share=True)
