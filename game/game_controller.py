from pokemon import pokemon_repository, pokemon_controller, pokemon_schemas
from game import game_repository
from fastapi import HTTPException




async def game_start(lobby_id: str) -> dict:
    lobby = await game_repository.get_lobby(lobby_id)
    if lobby == None:
        raise HTTPException(status_code=400, detail="Такого лобби не существует")
    if lobby["lobby_is_full"] == False:
        raise HTTPException(status_code=400, detail="Не хватает игроков")
    

    pokemon_1 = pokemon_schemas.Pokemon(pokemon_repository.create_pokemon())
    pokemon_2 = pokemon_schemas.Pokemon(pokemon_repository.create_pokemon())

    first_to_move = pokemon_controller.first_to_move(pokemon_1, pokemon_2)
    await game_repository.update_pokemons(lobby_id, pokemon_1, pokemon_2, first_to_move)

    return {
        "message" : "Игра начата",
        "first_to_move" : first_to_move,
        }




async def game_action(lobby_id: str, action: str, player_id: str) -> dict:
    lobby = await game_repository.get_lobby(lobby_id)
    if lobby == None:
        raise HTTPException(status_code=400, detail="Такого лобби не существует")
    if lobby['winner'] != None:
        raise HTTPException(status_code=400, detail="Игра уже закончена")
    
    
    move = lobby['current_move']
    if lobby[move]['id'] != player_id:
        raise HTTPException(status_code=400, detail="Сейчас не ваш ход")

    if move == 'player_one':
        this = lobby[move]['pokemon']
        other = lobby['player_two']['pokemon']
    if move == 'player_two':
        this = lobby[move]['pokemon']
        other = lobby['player_one']['pokemon']
    
    match action:
        case "attack":
            pokemon_controller.attack(this, other)
            is_end = pokemon_controller.is_alive(other)
            if not is_end:
                lobby['winner'] = move
                return {'message' : f'Игра закончена. Победил {move}'}
            game_repository.next_move(lobby_id)
            
        case "heal":
            pokemon_controller.heal(this)
            game_repository.next_move(lobby_id)
        case _:
            raise HTTPException(status_code=400, detail="Некорректное действие")

    return {"message" : "Ход успешно выполнен"}




async def game_status(lobby_id: str) -> dict:
    lobby = await game_repository.get_lobby(lobby_id)
    if lobby == None:
        raise HTTPException(status_code=400, detail="Такого лобби не существует")

    p1 = lobby["player_one"]["pokemon"]
    p2 = lobby["player_two"]["pokemon"]

    player_one_pokemon = p1.to_json() if p1 else None
    player_two_pokemon = p2.to_json() if p2 else None
    
    return {
        "message" : "Вся сводка информации",
        "is_started" : lobby['is_started'],
        "current_move" : lobby['current_move'],
        "winner" : lobby['winner'],
        "player_one" : player_one_pokemon,
        "player_two" : player_two_pokemon
    }