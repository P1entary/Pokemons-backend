from lobby import lobby_repository
from pokemon.pokemon_schemas import Pokemon
from fastapi import HTTPException

lobbies = lobby_repository.lobbies




async def start_game(lobby_id: str, pokemon_1: Pokemon, pokemon_2: Pokemon, move: bool) -> bool:
    lobby = lobbies.get(lobby_id)

    if lobby is None:
        raise HTTPException(status_code=400, detail="Лобби с таким id не существует")
    if lobby["lobby_is_full"] == False:
        raise HTTPException(status_code=400, detail="Не хватает игроков")
    
    lobby['player_one']['pokemon'] = pokemon_1
    lobby['player_two']['pokemon'] = pokemon_2

    if move == 0:
        lobby['current_move'] = 'player_one'
    else:
        lobby['current_move'] = 'player_two'

    lobby['is_gaming'] = 0
    lobby['winner'] = None

    return True




async def end_game(lobby_id: str, winner: str) -> bool:
    lobby = lobbies.get(lobby_id)

    if lobby is None:
        raise HTTPException(status_code=400, detail="Такого лобби не существует")
    
    lobby['is_gaming'] = 1
    lobby['current_move'] = None
    lobby['winner'] = winner

    return True




async def player_leave(lobby_id: str, player_id: str) -> bool:
    lobby = lobbies.get(lobby_id)

    if lobby is None:
        raise HTTPException(status_code=400, detail="Такого лобби не существует")

    players = [lobby["player_one"], lobby['player_two']]
    players_leaved = 0

    for player in players:

        if player["id"] == player_id:
            player['id'] = None
            lobby['lobby_is_full'] = False

        if player["id"] == None:
            players_leaved += 1
            

    if players_leaved == 2:
        del lobbies[lobby_id]

    return True




async def get_lobby(lobby_id: str) -> dict | None:
    lobby = lobbies.get(lobby_id)

    if lobby is None:
        raise HTTPException(status_code=400, detail="Такого лобби не существует")
    
    return lobby




def next_move(lobby_id: str) -> bool:
    lobby = lobbies.get(lobby_id)

    if lobby is None:
        raise HTTPException(status_code=400, detail="Такого лобби не существует")
    
    now = lobby['current_move']
    if now == 'player_one':
        lobby['current_move'] = 'player_two'
    if now == 'player_two':
        lobby['current_move'] = 'player_one'

    return True