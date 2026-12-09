

import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from implementations.user import User
from implementations.team import Team
from implementations.project_board import ProjectBoard

user_api = User()
team_api = Team()
board_api = ProjectBoard()


def handle_api(request, api, method_name, has_body=True):
    if has_body and request.method != "POST":
        return JsonResponse({"error": "Use POST method"}, status=405)

    if not has_body and request.method != "GET":
        return JsonResponse({"error": "Use GET method"}, status=405)

    try:
        if has_body:
            data = json.loads(request.body.decode("utf-8"))
            result = getattr(api, method_name)(json.dumps(data))
        else:
            result = getattr(api, method_name)()

        if result is None:
            return JsonResponse({"message": "Success"})

        if isinstance(result, str):
            result = json.loads(result)

        return JsonResponse(result, safe=not isinstance(result, list))

    except (ValueError, KeyError, json.JSONDecodeError) as error:
        return JsonResponse({"error": str(error)}, status=400)


@csrf_exempt
def user_create(request):
    return handle_api(request, user_api, "create_user")


@csrf_exempt
def user_list(request):
    return handle_api(request, user_api, "list_users", False)


@csrf_exempt
def user_describe(request):
    return handle_api(request, user_api, "describe_user")


@csrf_exempt
def user_update(request):
    return handle_api(request, user_api, "update_user")


@csrf_exempt
def user_teams(request):
    return handle_api(request, user_api, "get_user_teams")


@csrf_exempt
def team_create(request):
    return handle_api(request, team_api, "create_team")


@csrf_exempt
def team_list(request):
    return handle_api(request, team_api, "list_teams", False)


@csrf_exempt
def team_describe(request):
    return handle_api(request, team_api, "describe_team")


@csrf_exempt
def team_update(request):
    return handle_api(request, team_api, "update_team")


@csrf_exempt
def team_add_users(request):
    return handle_api(request, team_api, "add_users_to_team")


@csrf_exempt
def team_remove_users(request):
    return handle_api(request, team_api, "remove_users_from_team")


@csrf_exempt
def team_users(request):
    return handle_api(request, team_api, "list_team_users")


@csrf_exempt
def board_create(request):
    return handle_api(request, board_api, "create_board")


@csrf_exempt
def board_close(request):
    return handle_api(request, board_api, "close_board")


@csrf_exempt
def task_create(request):
    return handle_api(request, board_api, "add_task")


@csrf_exempt
def task_update_status(request):
    return handle_api(request, board_api, "update_task_status")


@csrf_exempt
def board_list(request):
    return handle_api(request, board_api, "list_boards")


@csrf_exempt
def board_export(request):
    return handle_api(request, board_api, "export_board")
