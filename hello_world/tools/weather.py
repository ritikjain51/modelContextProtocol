# Weather Tools
"""
Provides weather-related tools and resources for the MCP server.
"""
from mcp.server.fastmcp import FastMCP


def register_weather_tools(mcp: FastMCP):
    """Register weather tools with the MCP server."""
    
    @mcp.tool()
    def get_weather(city: str) -> str:
        """Get the weather for a city."""
        return f"The weather in {city} is sunny with a temperature of 25°C."
    
    @mcp.resource("weather://{city}")
    def get_weather_resource(city: str) -> str:
        """Get the weather for a city as a resource."""
        return f"The weather in {city} is sunny with a temperature of 25°C."
    
    @mcp.prompt("weather_report")
    def weather_report(location: str) -> str:
        """Create a weather report prompt."""
        return f"""You are a weather reporter. Weather report for {location}?"""
