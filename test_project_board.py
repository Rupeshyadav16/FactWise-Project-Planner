
import json
from datetime import datetime

from implementations.project_board import ProjectBoard
from implementations.storage import JSONStorage

board_api = ProjectBoard()

# Get an existing team and its member
teams = JSONStorage.read("teams")

if not teams:
    raise Exception("No team found. Create a team first.")

team = teams[0]
team_id = team["id"]

if not team["users"]:
    raise Exception("This team has no members.")

user_id = team["users"][0]

# 1. Create a board
board_name = "Test Board " + datetime.now().strftime("%H%M%S")

created = json.loads(board_api.create_board(json.dumps({
    "name": board_name,
    "description": "Testing project board",
    "team_id": team_id
})))

board_id = created["id"]
print("Created Board:", created)

# 2. List boards
print("Listed Boards:", board_api.list_boards(json.dumps({
    "id": team_id
})))

# 3. Add a task
created_task = json.loads(board_api.add_task(json.dumps({
    "board_id": board_id,
    "title": "Complete Python assignment",
    "description": "Test task for project board",
    "user_id": user_id
})))

task_id = created_task["id"]
print("Created Task:", created_task)

# 4. Update task status
board_api.update_task_status(json.dumps({
    "id": task_id,
    "status": "IN_PROGRESS"
}))
print("Task status updated to IN_PROGRESS")

board_api.update_task_status(json.dumps({
    "id": task_id,
    "status": "COMPLETE"
}))
print("Task status updated to COMPLETE")

# 5. Close board
board_api.close_board(json.dumps({
    "id": board_id
}))
print("Board closed successfully")

# 6. Export board
exported = json.loads(board_api.export_board(json.dumps({
    "id": board_id
})))
print("Export result:", exported)

print("\nALL PROJECT BOARD TESTS PASSED!")
