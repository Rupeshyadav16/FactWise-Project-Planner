
import json
from team_base import TeamBase
from .storage import JSONStorage


class Team(TeamBase):

    def create_team(self, request: str) -> str:
        data = json.loads(request)

        name = data.get("name")
        description = data.get("description", "")
        admin = data.get("admin")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Team name is required")

        if len(name) > 64:
            raise ValueError("Team name cannot exceed 64 characters")

        if not isinstance(description, str) or len(description) > 128:
            raise ValueError("Description cannot exceed 128 characters")

        users = JSONStorage.read("users")

        if not any(u["id"] == admin for u in users):
            raise ValueError("Admin user does not exist")

        teams = JSONStorage.read("teams")

        if any(t["name"] == name for t in teams):
            raise ValueError("Team name already exists")

        team = {
            "id": JSONStorage.new_id(),
            "name": name,
            "description": description,
            "admin": admin,
            "users": [admin],
            "creation_time": JSONStorage.current_time()
        }

        teams.append(team)
        JSONStorage.write("teams", teams)

        return json.dumps({"id": team["id"]})

    def list_teams(self) -> str:
        teams = JSONStorage.read("teams")

        result = [
            {
                "name": t["name"],
                "description": t["description"],
                "creation_time": t["creation_time"],
                "admin": t["admin"]
            }
            for t in teams
        ]

        return json.dumps(result)

    def describe_team(self, request: str) -> str:
        data = json.loads(request)
        team_id = data.get("id")

        teams = JSONStorage.read("teams")

        for team in teams:
            if team["id"] == team_id:
                return json.dumps({
                    "name": team["name"],
                    "description": team["description"],
                    "creation_time": team["creation_time"],
                    "admin": team["admin"]
                })

        raise ValueError("Team not found")

    def update_team(self, request: str) -> str:
        data = json.loads(request)
        team_id = data.get("id")
        updated = data.get("team", {})

        teams = JSONStorage.read("teams")

        for team in teams:
            if team["id"] == team_id:

                new_name = updated.get("name", team["name"])
                new_description = updated.get(
                    "description", team["description"]
                )
                new_admin = updated.get("admin", team["admin"])

                if not isinstance(new_name, str) or not new_name.strip():
                    raise ValueError("Invalid team name")

                if len(new_name) > 64:
                    raise ValueError("Team name cannot exceed 64 characters")

                if not isinstance(new_description, str):
                    raise ValueError("Invalid description")

                if len(new_description) > 128:
                    raise ValueError("Description cannot exceed 128 characters")

                if any(
                    t["name"] == new_name and t["id"] != team_id
                    for t in teams
                ):
                    raise ValueError("Team name already exists")

                users = JSONStorage.read("users")

                if not any(u["id"] == new_admin for u in users):
                    raise ValueError("Admin user does not exist")

                if new_admin not in team["users"]:
                    raise ValueError("New admin must be a team member")

                team["name"] = new_name
                team["description"] = new_description
                team["admin"] = new_admin

                JSONStorage.write("teams", teams)
                return None

        raise ValueError("Team not found")

    def add_users_to_team(self, request: str):
        data = json.loads(request)
        team_id = data.get("id")
        user_ids = data.get("users")

        if not isinstance(user_ids, list):
            raise ValueError("Users must be a list")

        teams = JSONStorage.read("teams")
        users = JSONStorage.read("users")

        team = next((t for t in teams if t["id"] == team_id), None)

        if team is None:
            raise ValueError("Team not found")

        existing_ids = team["users"]
        new_ids = list(dict.fromkeys(
            uid for uid in user_ids if uid not in existing_ids
        ))

        if any(not any(u["id"] == uid for u in users) for uid in user_ids):
            raise ValueError("One or more users do not exist")

        if len(existing_ids) + len(new_ids) > 50:
            raise ValueError("A team cannot have more than 50 users")

        team["users"].extend(new_ids)
        JSONStorage.write("teams", teams)
        return None

    def remove_users_from_team(self, request: str):
        data = json.loads(request)
        team_id = data.get("id")
        user_ids = data.get("users")

        if not isinstance(user_ids, list):
            raise ValueError("Users must be a list")

        teams = JSONStorage.read("teams")

        team = next((t for t in teams if t["id"] == team_id), None)

        if team is None:
            raise ValueError("Team not found")

        if team["admin"] in user_ids:
            raise ValueError("Transfer admin role before removing admin")

        team["users"] = [
            uid for uid in team["users"] if uid not in user_ids
        ]

        JSONStorage.write("teams", teams)
        return None

    def list_team_users(self, request: str):
        data = json.loads(request)
        team_id = data.get("id")

        teams = JSONStorage.read("teams")
        users = JSONStorage.read("users")

        team = next((t for t in teams if t["id"] == team_id), None)

        if team is None:
            raise ValueError("Team not found")

        result = []

        for user in users:
            if user["id"] in team["users"]:
                result.append({
                    "id": user["id"],
                    "name": user["name"],
                    "display_name": user["display_name"]
                })

        return json.dumps(result)
