# Example server params for new stdio-based mock MCP servers
SERVERS_PARAMS = [
    {"command": "python", "args": ["-u", "mock_mcp_servers/mock_mcp_knowledge_graph.py"]},
    {"command": "python", "args": ["-u", "mock_mcp_servers/mock_mcp_atlassian.py"]},
    {"command": "python", "args": ["-u", "mock_mcp_servers/mock_mcp_github.py"]},
]
