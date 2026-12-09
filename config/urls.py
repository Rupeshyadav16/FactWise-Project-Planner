
from django.contrib import admin
from django.urls import path
from planner import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # User APIs
    path('api/users/create/', views.user_create),
    path('api/users/list/', views.user_list),
    path('api/users/describe/', views.user_describe),
    path('api/users/update/', views.user_update),
    path('api/users/teams/', views.user_teams),

    # Team APIs
    path('api/teams/create/', views.team_create),
    path('api/teams/list/', views.team_list),
    path('api/teams/describe/', views.team_describe),
    path('api/teams/update/', views.team_update),
    path('api/teams/add-users/', views.team_add_users),
    path('api/teams/remove-users/', views.team_remove_users),
    path('api/teams/users/', views.team_users),

    # Project Board APIs
    path('api/boards/create/', views.board_create),
    path('api/boards/close/', views.board_close),
    path('api/boards/list/', views.board_list),
    path('api/boards/export/', views.board_export),

    # Task APIs
    path('api/tasks/create/', views.task_create),
    path('api/tasks/update-status/', views.task_update_status),
]
