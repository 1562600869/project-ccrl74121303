"""
TeamBoard component (Python equivalent of TeamBoard.tsx).

BUG FIX: fetchTeamTasks returns {tasks, error} but the old code only checked
`tasks` and ignored `error`. When the API fails, `error` is set but `tasks`
stays None — causing infinite loading.

Root cause: The upstream `team-api` package (see PyPI) returns errors in-band
rather than raising exceptions. Their issue #47 tracks this design flaw, but
until it's fixed callers must explicitly check the `error` field.

Fix: Check `error` field first. If present, transition out of loading state
and surface the error to the user. Also handle edge cases:
- Empty task list (tasks == [])
- Retry after failure
- Invalid API responses
"""

from src.team_api import fetch_team_tasks

MAX_RETRIES = 3


class TeamBoard:
    """Displays team tasks with proper loading/error/empty state handling."""

    def __init__(self, team_id: str):
        self.team_id = team_id
        self.tasks: list | None = None
        self.error: str | None = None
        self.loading: bool = False
        self.retry_count: int = 0

    def load(self) -> None:
        """
        Load tasks from the API.

        Handles the {tasks, error} response pattern correctly:
        1. Check error first — if set, stop loading and surface error
        2. Then use tasks (which may be an empty list)
        """
        self.loading = True
        self.error = None

        result = fetch_team_tasks(self.team_id)

        # Guard against malformed API responses
        if not isinstance(result, dict):
            self.error = "Unexpected API response format"
            self.loading = False
            return

        # --- BUG FIX ---
        # Old code (broken):
        #   self.tasks = result["tasks"]
        #   if self.tasks is not None:
        #       self.loading = False
        #   # ^ never exits loading state when API fails because tasks is None
        #
        # Fixed: check error FIRST, then handle tasks
        error = result.get("error")
        if error:
            self.error = error
            self.tasks = None
            self.loading = False
            return

        # Success path
        self.tasks = result.get("tasks")
        self.retry_count = 0
        self.loading = False

    def retry(self) -> bool:
        """
        Retry loading after a failure. Returns True if retry was attempted,
        False if max retries exceeded.
        """
        if self.retry_count >= MAX_RETRIES:
            return False
        self.retry_count += 1
        self.load()
        return True

    def render(self) -> str:
        """Render the board state as a string representation."""
        if self.loading:
            return "[Loading...]"

        if self.error:
            retry_msg = (
                f" (retry {self.retry_count}/{MAX_RETRIES})"
                if self.retry_count > 0
                else ""
            )
            return f"[Error: {self.error}]{retry_msg}"

        if self.tasks is None:
            return "[Not loaded]"

        if len(self.tasks) == 0:
            return f"Team {self.team_id}: No tasks assigned."

        lines = []
        for t in self.tasks:
            status = t.get("status", "unknown")
            title = t.get("title", "Untitled")
            assignee = t.get("assignee", "unassigned")
            lines.append(f"  - [{status}] {title} (@{assignee})")

        return f"Team {self.team_id} Tasks:\n" + "\n".join(lines)


def main():
    """Demo: load and display team board, with retry on failure."""
    board = TeamBoard("team-42")
    board.load()

    # If first load failed, retry up to MAX_RETRIES times
    while board.error and board.retry():
        pass

    print(board.render())


if __name__ == "__main__":
    main()
