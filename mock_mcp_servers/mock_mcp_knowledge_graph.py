from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Mock Knowledge Graph MCP Server")

@mcp.tool()
def create_entities(entities: list) -> dict:
    """Create entities in the knowledge graph."""
    return {"created": entities, "status": "success"}

@mcp.tool()
def create_relations(relations: list) -> dict:
    """Create relations in the knowledge graph."""
    return {"created_relations": relations, "status": "success"}

@mcp.tool()
def add_observations(entity_id: str, observations: list) -> dict:
    """Add observations to the knowledge graph."""
    return {"entity_id": entity_id, "observations_added": observations, "status": "success"}

@mcp.tool()
def delete_entities(entity_ids: list) -> dict:
    """Delete entities from the knowledge graph."""
    return {"deleted": entity_ids, "status": "success"}

@mcp.tool()
def delete_observations(entity_id: str, observation_ids: list) -> dict:
    """Delete observations from the knowledge graph."""
    return {"entity_id": entity_id, "deleted_observations": observation_ids, "status": "success"}

@mcp.tool()
def delete_relations(relation_ids: list) -> dict:
    """Delete relations from the knowledge graph."""
    return {"deleted_relations": relation_ids, "status": "success"}

@mcp.tool()
def read_graph() -> dict:
    """Read the knowledge graph."""
    return {
        "nodes": [
            {"id": "n1", "type": "Person", "name": "Alice"},
            {"id": "n2", "type": "Company", "name": "Acme Corp"}
        ],
        "relations": [
            {"id": "r1", "source": "n1", "target": "n2", "type": "works_at"}
        ]
    }

@mcp.tool()
def search_nodes(query: str = "Alice") -> list:
    """Search nodes in the knowledge graph."""
    return [
        {"id": "n1", "type": "Person", "name": "Alice"}
    ]

@mcp.tool()
def open_nodes(node_ids: list) -> dict:
    """Open nodes in the knowledge graph."""
    return {"opened": node_ids, "status": "success"}

if __name__ == "__main__":
    mcp.run(transport="stdio")