
import json
from datetime import datetime

from implementations.user import User

user_api = User()

# Generate a unique username for every test run
unique_name = "rupesh_" + datetime.now().strftime("%H%M%S%f")

# Create user
response = user_api.create_user(json.dumps({
    "name": unique_name,
    "display_name": "Rupesh Yadav"
}))

print("Created User:", response)

# List users
print("All Users:", user_api.list_users())

# Describe user
user_id = json.loads(response)["id"]

print("User Details:", user_api.describe_user(
    json.dumps({"id": user_id})
))

print("\nUSER TEST PASSED!")
