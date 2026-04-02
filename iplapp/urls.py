from django.urls import path
from iplapp.views import *

urlpatterns = [
    path('players/', player_view, name='player-list'),
    path('insert_one/', insert_one_player, name='insert-one'),
    path('insert_many/', insert_many_players, name='insert-many'),
    path('insert_csk/', insert_csk, name='insert-csk'),
    path('get_player_by_team/<str:team>/', player_team_by_team, name='player-team-by-team'),
    path('get_player_runs/<int:runs>/', player_runs, name='player-runs-greater-than'),
    path('update_player/<int:p_id>/', update_player, name='update-player'),
    path('delete_player/<int:p_id>/', delete_player, name='delete-player'),
]
