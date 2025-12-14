from mcp.server import Server
from mcp_server.tools import rag_tools, itsm_tools, app_tools

server = Server("enterprise-mcp")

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
