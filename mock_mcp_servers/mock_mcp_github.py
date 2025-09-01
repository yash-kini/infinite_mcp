from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Mock GitHub MCP Server")

@mcp.tool()
def list_workflows(repo: str = "octocat/Hello-World") -> list:
    """List GitHub workflows."""
    return [
        {"id": 1, "name": "CI", "state": "active"},
        {"id": 2, "name": "Deploy", "state": "inactive"}
    ]

@mcp.tool()
def get_workflow(repo: str, workflow_id: int) -> dict:
    """Get a GitHub workflow."""
    return {"id": workflow_id, "name": "CI", "state": "active", "repo": repo}

@mcp.tool()
def trigger_workflow(repo: str, workflow_id: int, ref: str = "main") -> dict:
    """Trigger a GitHub workflow."""
    return {"workflow_id": workflow_id, "repo": repo, "ref": ref, "status": "triggered"}

@mcp.tool()
def get_workflow_usage(repo: str, workflow_id: int) -> dict:
    """Get GitHub workflow usage."""
    return {"workflow_id": workflow_id, "minutes_used": 120, "repo": repo}

@mcp.tool()
def get_workflow_run(repo: str, run_id: int) -> dict:
    """Get a GitHub workflow run."""
    return {"run_id": run_id, "status": "completed", "conclusion": "success", "repo": repo}

@mcp.tool()
def get_workflow_run_jobs(repo: str, run_id: int) -> list:
    """Get jobs in a GitHub workflow run."""
    return [
        {"id": 101, "name": "build", "status": "success"},
        {"id": 102, "name": "test", "status": "success"}
    ]

@mcp.tool()
def cancel_workflow_run(repo: str, run_id: int) -> dict:
    """Cancel a GitHub workflow run."""
    return {"run_id": run_id, "status": "cancelled", "repo": repo}

@mcp.tool()
def list_repos(user: str = "octocat") -> list:
    """List GitHub repositories."""
    return [
        {"name": "Hello-World", "private": False},
        {"name": "Test-Repo", "private": True}
    ]

@mcp.tool()
def get_repo(repo: str) -> dict:
    """Get a GitHub repository."""
    return {"name": repo, "private": False, "description": "Sample repo."}

@mcp.tool()
def list_issues(repo: str) -> list:
    """List issues in a repository."""
    return [
        {"id": 1, "title": "Bug report", "state": "open"},
        {"id": 2, "title": "Feature request", "state": "closed"}
    ]

@mcp.tool()
def get_issue(repo: str, issue_id: int) -> dict:
    """Get a GitHub issue."""
    return {"id": issue_id, "title": "Bug report", "body": "There is a problem.", "state": "open"}

@mcp.tool()
def create_issue(repo: str, title: str, body: str) -> dict:
    """Create a GitHub issue."""
    return {"id": 3, "title": title, "body": body, "state": "open"}

@mcp.tool()
def update_issue(repo: str, issue_id: int, fields: dict) -> dict:
    """Update a GitHub issue."""
    return {"id": issue_id, "updated_fields": fields, "state": "updated"}

@mcp.tool()
def list_pull_requests(repo: str) -> list:
    """List pull requests."""
    return [
        {"id": 10, "title": "Add new feature", "state": "open"},
        {"id": 11, "title": "Fix bug", "state": "closed"}
    ]

@mcp.tool()
def get_pull_request(repo: str, pr_id: int) -> dict:
    """Get a GitHub pull request."""
    return {"id": pr_id, "title": "Add new feature", "state": "open", "body": "Implements new feature."}

@mcp.tool()
def create_pull_request(repo: str, title: str, body: str, head: str, base: str) -> dict:
    """Create a GitHub pull request."""
    return {"id": 12, "title": title, "body": body, "head": head, "base": base, "state": "open"}

@mcp.tool()
def update_pull_request(repo: str, pr_id: int, fields: dict) -> dict:
    """Update a GitHub pull request."""
    return {"id": pr_id, "updated_fields": fields, "state": "updated"}

@mcp.tool()
def merge_pull_request(repo: str, pr_id: int) -> dict:
    """Merge a GitHub pull request."""
    return {"id": pr_id, "state": "merged"}

@mcp.tool()
def list_reviews(repo: str, pr_id: int) -> list:
    """List pull request reviews."""
    return [
        {"id": 1001, "user": "bob", "state": "APPROVED"},
        {"id": 1002, "user": "carol", "state": "CHANGES_REQUESTED"}
    ]

@mcp.tool()
def get_review(repo: str, pr_id: int, review_id: int) -> dict:
    """Get a pull request review."""
    return {"id": review_id, "user": "bob", "state": "APPROVED", "body": "Looks good!"}

@mcp.tool()
def request_review(repo: str, pr_id: int, reviewers: list) -> dict:
    """Request a pull request review."""
    return {"id": pr_id, "requested_reviewers": reviewers, "state": "review_requested"}

if __name__ == "__main__":
    mcp.run(transport="stdio")
