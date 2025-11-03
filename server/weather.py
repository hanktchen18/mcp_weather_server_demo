from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP

# Initialize MCP server
mcp = FastMCP("weather")

# Constants
NW_API_KEY = "https://api.weather.gov"
USER_AGENT = "weather-app/1.0"

async def make_nws_request(url: str) -> dict[str, Any] | None:
    """Make a request to the NWS API and return the response as a dictionary.
    """
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/geo+json",
    }
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception:
            return None
            
def format_alert(feature: dict) -> str:
    """Format an alert feature as a readable string."""
    props = feature["properties"]
    return f"""
        Event: {props.get("event", "Unknown")}
        Description: {props.get("description", "Unknown")}
        Severity: {props.get("severity", "Unknown")}
        Effective: {props.get("effective", "Unknown")}
        Expires: {props.get("expires", "Unknown")}
        Updated: {props.get("updated", "Unknown")}
        Sent: {props.get("sent", "Unknown")}
        """

@mcp.tool()
async def get_alerts(state: str) -> str:
    # Docstring for the tool
    """Get the weather alerts for a US state.
    
    Args:
        state: Two-letter US state code (e.g. "CA", "NY")
    """
    url = f"{NW_API_KEY}/alerts/active/area/{state}"
    data = await make_nws_request(url)
 
    if not data or "features" not in data:
        return "Unable to fetch alerts or no alerts found."

    if not data["features"]:
        return "No active alerts for this state."

    alerts = [format_alert(feature) for feature in data["features"]]
    return "\n---\n".join(alerts)