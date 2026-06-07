# ccrl74121303 - Coding Task

Fix `TeamBoard.tsx`: `fetchTeamTasks` returns `{tasks, error}` but the component only checks `tasks` and ignores `error`. When API fails, error is set but tasks stays null — causing infinite loading. Check upstream PyPI package `team-api` for recent issue/PR about error handling.

## Requirements
- Language: Python
- Type: 内部bug修复
- Please implement a complete solution in the appropriate files
- Create files in the src/ directory
- Make sure the code is runnable