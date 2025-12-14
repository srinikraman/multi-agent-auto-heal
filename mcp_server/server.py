import sys
import os

# Add project root to sys.path to allow running as script
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from mcp.server.fastmcp import FastMCP

try:
    from mcp_server.tools import rag_tools, itsm_tools, app_tools
except ImportError:
    # Fallback for when running directly from the mcp_server directory
    from tools import rag_tools, itsm_tools, app_tools

server = FastMCP("enterprise-mcp")

# Register tools
server.tool()(rag_tools.search_application_docs)
server.tool()(rag_tools.get_sop)

server.tool()(itsm_tools.create_incident)
server.tool()(itsm_tools.update_incident)
server.tool()(itsm_tools.close_incident)

server.tool()(app_tools.check_app_health)
server.tool()(app_tools.get_recent_logs)

if __name__ == "__main__":
    server.run()
