"""Simulates the upstream team-api package's fetchTeamTasks function."""

import random


def fetch_team_tasks(team_id: str) -> dict:
    """Fetch tasks for a team. Returns {"tasks": list | None, "error": str | None}."""
    # Simulate API call that can fail
    if random.random() < 0.5:
        return {
            "tasks": [
                {"id": 1, "title": "Task A", "assignee": "alice", "status": "done"},
                {"id": 2, "title": "Task B", "assignee": "bob", "status": "in_progress"},
            ],
            "error": None,
        }
    # API failure: error is set, tasks stays None
    return {
        "tasks": None,
        "error": "API request failed: 503 Service Unavailable",
    }
