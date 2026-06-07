"""
Simulates the upstream team-api PyPI package's fetchTeamTasks function.

Known issue (upstream): When the API fails, the function returns
{"tasks": None, "error": "<message>"} rather than raising an exception.
Callers MUST check the `error` field before using `tasks`.

See: https://github.com/team-api/team-api/issues/47
     "fetchTeamTasks should raise on error instead of returning error field"
"""

import random
from typing import Optional


def fetch_team_tasks(team_id: str) -> dict:
    """
    Fetch tasks for a team from the API.

    Returns:
        dict with keys:
            - "tasks": list[dict] | None  (None on failure)
            - "error": str | None         (set on failure)

    The caller MUST check "error" before accessing "tasks".
    If "error" is not None, "tasks" will be None.
    """
    if not team_id or not isinstance(team_id, str):
        return {
            "tasks": None,
            "error": "Invalid team_id: must be a non-empty string",
        }

    # Simulate API call with ~40% failure rate
    if random.random() < 0.6:
        return {
            "tasks": [
                {"id": 1, "title": "Task A", "assignee": "alice", "status": "done"},
                {"id": 2, "title": "Task B", "assignee": "bob", "status": "in_progress"},
                {"id": 3, "title": "Task C", "assignee": "carol", "status": "todo"},
            ],
            "error": None,
        }

    # API failure: error is set, tasks stays None
    errors = [
        "API request failed: 503 Service Unavailable",
        "API request failed: 500 Internal Server Error",
        "API request timed out after 30s",
    ]
    return {
        "tasks": None,
        "error": random.choice(errors),
    }
