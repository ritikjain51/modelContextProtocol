from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("WeatherDemo")

# Add a weather tool
@mcp.tool()
def get_weather(city: str) -> str:
    """Get the weather for a city"""
    return f"The weather in {city} is sunny with a temperature of 25°C."

# Add a dynamic weather resource
@mcp.resource("weather://{city}")
def get_weather_resource(city: str) -> str:
    """Get the weather for a city"""
    return f"The weather in {city} is sunny with a temperature of 25°C."

# Add a dynamic weather resource with a different URL
@mcp.prompt("weather_report")
def weather_report(location: str) -> str:
    """Create a weather report prompt."""
    return f"""You are a weather reporter. Weather report for {location}?"""


if __name__ == "__main__":
    # Start the server
    mcp.run()