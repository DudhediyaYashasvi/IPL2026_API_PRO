from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from iplapp.models import Player
from iplapp.serializer import PlayerSerializer

# Create your views here.
@api_view(['GET'])
def player_view(request):
    players=Player.objects.all()
    serializer=PlayerSerializer(players,many=True)
    return Response(serializer.data)

@api_view(['POST'])
def insert_one_player(request):
    serializer=PlayerSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)
@api_view(['POST'])
def insert_many_players(request):
    if isinstance(request.data, list):
        serializer = PlayerSerializer(data=request.data, many=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    return Response({"error": "Expected a list of player data."}, status=400)

@api_view(['POST'])
def insert_csk(request):
    if isinstance(request.data, list):
        serializer = PlayerSerializer(data=request.data, many=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    return Response({"error": "Expected a list of player data."}, status=400)

@api_view(['GET'])
def player_team_by_team(request,team):
    players = Player.objects.filter(tname=team)
    serializer = PlayerSerializer(players, many=True)
    return Response(serializer.data)
@api_view(['GET'])
def player_runs(request,runs):
    runs=request.GET.get("runs")
    players = Player.objects.filter(runs__gt=runs)
    serializer = PlayerSerializer(players, many=True)
    return Response(serializer.data)
@api_view(['PUT'])
def update_player(request,p_id):
    try:
        player_obj = Player.objects.get(p_id=p_id)
    except Player.DoesNotExist:
        return Response({'detail': 'Player not found.'}, status=404)

    serializer = PlayerSerializer(player_obj, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=200)
    return Response(serializer.errors, status=400)


@api_view(['DELETE'])
def delete_player(request,p_id):
    try:
        player_obj = Player.objects.get(p_id=p_id)
    except Player.DoesNotExist:
        return Response({'detail': 'Player not found.'}, status=404)

    player_obj.delete()
    return Response(status=204)