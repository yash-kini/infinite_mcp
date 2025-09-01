from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Mock Atlassian MCP Server")

@mcp.tool()
def jira_get_issue(issue_id: str = "PROJ-123") -> dict:
    """Get a JIRA issue."""
    return {
        "id": issue_id,
        "summary": "Bug in login flow",
        "status": "In Progress",
        "assignee": "alice",
        "description": "Users are unable to log in with Google OAuth.",
        "created": "2025-07-01T10:00:00Z"
    }

@mcp.tool()
def jira_search(jql: str = "project = PROJ AND status = 'In Progress'") -> list:
    """Search JIRA issues."""
    return [
        {"id": "PROJ-123", "summary": "Bug in login flow", "status": "In Progress"},
        {"id": "PROJ-124", "summary": "Add dark mode", "status": "In Progress"}
    ]

@mcp.tool()
def jira_create_issue(summary: str, description: str, assignee: str = "alice") -> dict:
    """Create a JIRA issue."""
    return {
        "id": "PROJ-125",
        "summary": summary,
        "status": "To Do",
        "assignee": assignee,
        "description": description,
        "created": "2025-07-08T12:00:00Z"
    }

@mcp.tool()
def jira_update_issue(issue_id: str, fields: dict) -> dict:
    """Update a JIRA issue."""
    return {
        "id": issue_id,
        "updated_fields": fields,
        "status": "Updated"
    }

@mcp.tool()
def jira_transition_issue(issue_id: str, transition: str) -> dict:
    """Transition a JIRA issue."""
    return {
        "id": issue_id,
        "transition": transition,
        "status": "Transitioned"
    }

@mcp.tool()
def jira_add_comment(issue_id: str, comment: str) -> dict:
    """Add a comment to a JIRA issue."""
    return {
        "id": issue_id,
        "comment": comment,
        "created": "2025-07-08T13:00:00Z"
    }

@mcp.tool()
def confluence_search(query: str = "project documentation") -> list:
    """Search Confluence pages."""
    return [
        {"id": "123", "title": "Project Overview", "url": "https://confluence.example.com/display/PROJ/Overview"},
        {"id": "124", "title": "API Reference", "url": "https://confluence.example.com/display/PROJ/API"}
    ]

@mcp.tool()
def confluence_get_page(page_id: str = "123") -> dict:
    """Get a Confluence page."""
    return {
        "id": page_id,
        "title": "Project Overview",
        "content": "This page contains an overview of the project.",
        "url": "https://confluence.example.com/display/PROJ/Overview"
    }

@mcp.tool()
def confluence_create_page(title: str, content: str) -> dict:
    """Create a Confluence page."""
    return {
        "id": "125",
        "title": title,
        "content": content,
        "url": "https://confluence.example.com/display/PROJ/" + title.replace(" ", "_")
    }

@mcp.tool()
def confluence_update_page(page_id: str, content: str) -> dict:
    """Update a Confluence page."""
    return {
        "id": page_id,
        "content": content,
        "status": "Updated"
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")
