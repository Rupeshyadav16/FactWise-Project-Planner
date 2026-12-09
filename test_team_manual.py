
import json
from datetime import datetime

from implementations.team import Team
from implementations.storage import JSONStorage

team_api = Team()

users = JSONStorage.read("users")

if not users:
    raise Exception("Create a user first")

admin_id = users[0]["id"]

# Generate a unique team name
team_name = "Development Team " + datetime.now().strftime("%H%M%S%f")

response = team_api.create_team(json.dumps({
    "name": team_name,
    "description": "Software development project",
    "admin": admin_id
}))

print("Created Team:", response)

team_id = json.loads(response)["id"]

print("All Teams:", team_api.list_teams())

print("Team Details:", team_api.describe_team(
    json.dumps({"id": team_id})
))

print("Team Members:", team_api.list_team_users(
    json.dumps({"id": team_id})
))

print("\nTEAM TEST PASSED!")
