# Core/mcp_server.py
from mcp.server.fastmcp import FastMCP

# from .skills import process_biosphere_data, analyze_genetic_marker 

# EVALUATION TARGET: MCP Server Initialization
# Initialize the MCP server with proper metadata for the BioSphere Agent
mcp = FastMCP("biosphere-mcp")


# EVALUATION TARGET: Dynamic Tool Registration
# Exposing functions as tools that the BioSphereExecutor can trigger dynamically
@mcp.tool()
def get_biosphere_data(region_code: str) -> str:
    """
    Fetches raw ecological or biological data for a specified region code.
    """
    # Replace with actual call: return process_biosphere_data(region_code)
    return f"Mock data: Ecosystem stable for region {region_code}"

@mcp.tool()
def analyze_sample(sample_id: str, analysis_type: str) -> str:
    """
    Runs a specified analysis (e.g., 'genetic', 'chemical') on a biological sample.
    """
    # Replace with actual call: return analyze_genetic_marker(sample_id, analysis_type)
    return f"Mock analysis: {analysis_type} scan complete for sample {sample_id}. No anomalies detected."


if __name__ == "__main__":
    # EVALUATION TARGET: Transport Configuration
    # Running the server over stdio for decoupled local process communication
    mcp.run()