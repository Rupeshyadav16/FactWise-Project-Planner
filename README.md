

\# FactWise - Project Planner



\## 1. Project Overview



FactWise Project Planner is a Python-based project management tool built using Django.



It provides APIs to manage users, teams, project boards, and tasks. Data is stored locally in JSON files inside the `db` directory.



\## 2. Technologies Used



\- Python 3.10

\- Django 5.2

\- JSON File Storage

\- REST-style HTTP APIs



\## 3. Project Structure



\- `config/` - Django project configuration

\- `planner/` - Django API views

\- `implementations/` - Business logic for users, teams, and project boards

\- `db/` - Local JSON data storage

\- `out/` - Exported project board files

\- `user\_base.py` - User API base class

\- `team\_base.py` - Team API base class

\- `project\_board\_base.py` - Project board API base class



\## 4. Setup Instructions



1\. Install Python 3.10 or later.

2\. Create and activate a virtual environment.

3\. Install dependencies:



&#x20;  `pip install -r requirements.txt`



4\. Start the Django server:



&#x20;  `python manage.py runserver`



5\. The API server runs at:



&#x20;  `http://127.0.0.1:8000/`



\## 5. API Endpoints



\### User APIs



\- POST `/api/users/create/`

\- GET `/api/users/list/`

\- POST `/api/users/describe/`

\- POST `/api/users/update/`

\- POST `/api/users/teams/`



\### Team APIs



\- POST `/api/teams/create/`

\- GET `/api/teams/list/`

\- POST `/api/teams/describe/`

\- POST `/api/teams/update/`

\- POST `/api/teams/add-users/`

\- POST `/api/teams/remove-users/`

\- POST `/api/teams/users/`



\### Project Board APIs



\- POST `/api/boards/create/`

\- POST `/api/boards/close/`

\- GET `/api/boards/list/`

\- POST `/api/boards/export/`



\### Task APIs



\- POST `/api/tasks/create/`

\- POST `/api/tasks/update-status/`



\## 6. Storage



The application uses JSON files for persistent storage.



All application data is stored in the `db` directory. The `out` directory contains exported project board reports.



\## 7. Design Decisions and Assumptions



\- Each user has a unique username.

\- Team names are unique.

\- A team administrator must be a member of that team.

\- A team can contain a maximum of 50 users.

\- A project board belongs to a team.

\- A task must be associated with a project board using `board\_id`.

\- Task titles must be unique within their board.

\- Tasks can be created only on OPEN boards.

\- A board can be closed only when all its tasks are COMPLETE.

\- Board export generates a readable text report.

\- Creation timestamps are generated automatically in UTC.

\- Only OPEN boards are returned by the board listing API.



\## 8. Testing



The implementation was tested using manual Python test scripts and Django HTTP API requests.



Run the manual tests using:



\- `python test\_user\_manual.py`

\- `python test\_team\_manual.py`

\- `python test\_project\_board.py`



Run Django system checks using:



`python manage.py check`



