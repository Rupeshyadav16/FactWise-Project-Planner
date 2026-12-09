
import json
from pathlib import Path

from project_board_base import ProjectBoardBase
from .storage import JSONStorage


class ProjectBoard(ProjectBoardBase):

    def create_board(self, request: str) -> str:
        data = json.loads(request)

        name = data.get("name")
        description = data.get("description", "")
        team_id = data.get("team_id")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Board name is required")

        if len(name) > 64:
            raise ValueError("Board name cannot exceed 64 characters")

        if not isinstance(description, str) or len(description) > 128:
            raise ValueError("Description cannot exceed 128 characters")

        teams = JSONStorage.read("teams")
        team = next((t for t in teams if t["id"] == team_id), None)

        if team is None:
            raise ValueError("Team not found")

        boards = JSONStorage.read("boards")

        if any(b["name"] == name and b["team_id"] == team_id
               for b in boards):
            raise ValueError("Board name already exists in this team")

        board = {
            "id": JSONStorage.new_id(),
            "name": name,
            "description": description,
            "team_id": team_id,
            "status": "OPEN",
            "creation_time": JSONStorage.current_time(),
            "end_time": None
        }

        boards.append(board)
        JSONStorage.write("boards", boards)

        return json.dumps({"id": board["id"]})

    def close_board(self, request: str) -> str:
        data = json.loads(request)
        board_id = data.get("id")

        boards = JSONStorage.read("boards")
        board = next((b for b in boards if b["id"] == board_id), None)

        if board is None:
            raise ValueError("Board not found")

        if board["status"] == "CLOSED":
            raise ValueError("Board is already closed")

        tasks = JSONStorage.read("tasks")
        board_tasks = [t for t in tasks if t["board_id"] == board_id]

        if any(t["status"] != "COMPLETE" for t in board_tasks):
            raise ValueError("All tasks must be COMPLETE before closing")

        board["status"] = "CLOSED"
        board["end_time"] = JSONStorage.current_time()

        JSONStorage.write("boards", boards)
        return None

    def add_task(self, request: str) -> str:
        data = json.loads(request)

        board_id = data.get("board_id")
        title = data.get("title")
        description = data.get("description", "")
        user_id = data.get("user_id")

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title is required")

        if len(title) > 64:
            raise ValueError("Task title cannot exceed 64 characters")

        if not isinstance(description, str) or len(description) > 128:
            raise ValueError("Description cannot exceed 128 characters")

        boards = JSONStorage.read("boards")
        board = next((b for b in boards if b["id"] == board_id), None)

        if board is None:
            raise ValueError("Board not found")

        if board["status"] != "OPEN":
            raise ValueError("Tasks can only be added to OPEN boards")

        teams = JSONStorage.read("teams")
        team = next((t for t in teams if t["id"] == board["team_id"]), None)

        if team is None or user_id not in team["users"]:
            raise ValueError("User must be a member of the board's team")

        tasks = JSONStorage.read("tasks")

        if any(t["title"] == title and t["board_id"] == board_id
               for t in tasks):
            raise ValueError("Task title already exists on this board")

        task = {
            "id": JSONStorage.new_id(),
            "board_id": board_id,
            "title": title,
            "description": description,
            "user_id": user_id,
            "status": "OPEN",
            "creation_time": JSONStorage.current_time()
        }

        tasks.append(task)
        JSONStorage.write("tasks", tasks)

        return json.dumps({"id": task["id"]})

    def update_task_status(self, request: str):
        data = json.loads(request)

        task_id = data.get("id")
        status = data.get("status")

        allowed_statuses = ["OPEN", "IN_PROGRESS", "COMPLETE"]

        if status not in allowed_statuses:
            raise ValueError("Invalid task status")

        tasks = JSONStorage.read("tasks")

        for task in tasks:
            if task["id"] == task_id:
                task["status"] = status
                JSONStorage.write("tasks", tasks)
                return None

        raise ValueError("Task not found")

    def list_boards(self, request: str) -> str:
        data = json.loads(request)
        team_id = data.get("id")

        teams = JSONStorage.read("teams")

        if not any(t["id"] == team_id for t in teams):
            raise ValueError("Team not found")

        boards = JSONStorage.read("boards")

        result = [
            {
                "id": b["id"],
                "name": b["name"]
            }
            for b in boards
            if b["team_id"] == team_id and b["status"] == "OPEN"
        ]

        return json.dumps(result)

    def export_board(self, request: str) -> str:
        data = json.loads(request)
        board_id = data.get("id")

        boards = JSONStorage.read("boards")
        board = next((b for b in boards if b["id"] == board_id), None)

        if board is None:
            raise ValueError("Board not found")

        tasks = JSONStorage.read("tasks")
        board_tasks = [t for t in tasks if t["board_id"] == board_id]

        output_dir = Path(__file__).resolve().parent.parent / "out"
        output_dir.mkdir(parents=True, exist_ok=True)

        filename = f"board_{board_id}.txt"
        file_path = output_dir / filename

        with file_path.open("w", encoding="utf-8") as file:
            file.write("=" * 60 + "\n")
            file.write(f"PROJECT BOARD: {board['name']}\n")
            file.write("=" * 60 + "\n")
            file.write(f"Description : {board['description']}\n")
            file.write(f"Status      : {board['status']}\n")
            file.write(f"Created     : {board['creation_time']}\n")
            file.write(f"Ended       : {board['end_time'] or 'Not closed'}\n")
            file.write("-" * 60 + "\n")
            file.write(f"TOTAL TASKS: {len(board_tasks)}\n\n")

            for number, task in enumerate(board_tasks, start=1):
                file.write(f"Task {number}: {task['title']}\n")
                file.write(f"Description : {task['description']}\n")
                file.write(f"Assigned To : {task['user_id']}\n")
                file.write(f"Status      : {task['status']}\n")
                file.write(f"Created     : {task['creation_time']}\n")
                file.write("-" * 60 + "\n")

        return json.dumps({"out_file": filename})
