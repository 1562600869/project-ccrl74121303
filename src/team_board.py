"""
TeamBoard component (Python equivalent).

BUG FIX: fetchTeamTasks returns {tasks, error} but the old code only checked
`tasks` and ignored `error`. When the API fails, `error` is set but `tasks`
stays None — causing infinite loading.

Fix: check `error` first. If present, stop loading and surface the error.
"""

from src.team_api import fetch_team_tasks


class TeamBoard:
    def __init__(self, team_id: str):
        self.team_id = team_id
        self.tasks = None
        self.error = None
        self.loading = True

    def load(self):
        self.loading = True
        self.error = None

        result = fetch_team_tasks(self.team_id)

        # --- BUG FIX ---
        # Old code (broken):
        #   self.tasks = result["tasks"]
        #   if self.tasks is not None:
        #       self.loading = False
        #   # ^ never stops loading on API error because tasks stays None
        #
        # Fixed: check error first, then tasks
        if result["error"]:
            self.error = result["error"]
            self.loading = False
            return

        self.tasks = result["tasks"]
        self.loading = False

    def render(self) -> str:
        if self.loading:
            return "[Loading...]"
        if self.error:
            return f"[Error: {self.error}]"
        if not self.tasks:
            return "[No tasks]"
        lines = [f"  - [{t['status']}] {t['title']} (@{t['assignee']})" for t in self.tasks]
        return f"Team {self.team_id} Tasks:\n" + "\n".join(lines)


if __name__ == "__main__":
    board = TeamBoard("team-42")
    board.load()
    print(board.render())
