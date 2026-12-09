
import json
from user_base import UserBase
from .storage import JSONStorage


class User(UserBase):

    def create_user(self, request: str) -> str:
        data = json.loads(request)

        name = data.get("name")
        display_name = data.get("display_name")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("User name is required")

        if not isinstance(display_name, str) or not display_name.strip():
            raise ValueError("Display name is required")

        if len(name) > 64:
            raise ValueError("User name cannot exceed 64 characters")

        if len(display_name) > 64:
            raise ValueError("Display name cannot exceed 64 characters")

        users = JSONStorage.read("users")

        if any(u["name"] == name for u in users):
            raise ValueError("User name already exists")

        user = {
            "id": JSONStorage.new_id(),
            "name": name,
            "display_name": display_name,
            "creation_time": JSONStorage.current_time()
        }

        users.append(user)
        JSONStorage.write("users", users)

        return json.dumps({"id": user["id"]})

    def list_users(self) -> str:
        users = JSONStorage.read("users")

        result = [
            {
                "name": u["name"],
                "display_name": u["display_name"],
                "creation_time": u["creation_time"]
            }
            for u in users
        ]

        return json.dumps(result)

    def describe_user(self, request: str) -> str:
        data = json.loads(request)
        user_id = data.get("id")

        users = JSONStorage.read("users")

        for user in users:
            if user["id"] == user_id:
                return json.dumps({
                    "name": user["name"],
                    "display_name": user["display_name"],
                    "creation_time": user["creation_time"]
                })

        raise ValueError("User not found")

    def update_user(self, request: str) -> str:
        data = json.loads(request)
        user_id = data.get("id")
        updated_data = data.get("user", {})

        users = JSONStorage.read("users")

        for user in users:
            if user["id"] == user_id:

                if "name" in updated_data:
                    raise ValueError("User name cannot be updated")

                if "display_name" in updated_data:
                    display_name = updated_data["display_name"]

                    if not isinstance(display_name, str) or not display_name.strip():
                        raise ValueError("Invalid display name")

                    if len(display_name) > 128:
                        raise ValueError("Display name cannot exceed 128 characters")

                    user["display_name"] = display_name

                JSONStorage.write("users", users)
                return None

        raise ValueError("User not found")

    def get_user_teams(self, request: str) -> str:
        data = json.loads(request)
        user_id = data.get("id")

        users = JSONStorage.read("users")

        if not any(u["id"] == user_id for u in users):
            raise ValueError("User not found")

        teams = JSONStorage.read("teams")

        result = []

        for team in teams:
            if user_id in team.get("users", []):
                result.append({
                    "name": team["name"],
                    "description": team["description"],
                    "creation_time": team["creation_time"]
                })

        return json.dumps(result)
