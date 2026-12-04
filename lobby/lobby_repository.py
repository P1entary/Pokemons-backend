import uuid
from random import shuffle

# бд лобби
lobbies = {}

# функция создания лобби
async def create_lobby() -> dict:
    lobby_id = uuid.uuid4().hex[:5].upper()
    player_id = uuid.uuid4().hex[:10].upper()

    # перемешка массива
    sides = ['one', 'two']
    shuffle(sides)
    first_side, second_side = sides
    
    lobbies.update({lobby_id : {
        "lobby_is_full" : False,
        f"player_{first_side}" : {
            "id" : player_id,
            "pokemon" : None
        },
        f"player_{second_side}" : {
            "id" : None,
            "pokemon" : None
        },
        "current_move" : None,
        "is_started" : None,
        'winner' : None
        }})
    
    return {
        "message" : "Лобби успешно создано",
        "lobby_id" : lobby_id,
        "player_id" : player_id,
        "role" : f"player_{first_side}"
        }


# функция подключения к лобби
async def join_lobby(lobby_id: str) -> dict | None:
    try:
        if lobbies[lobby_id]['lobby_is_full'] == False:
            lobbies[lobby_id]['lobby_is_full'] = True

            player_id = uuid.uuid4().hex[:10].upper()
            if lobbies[lobby_id][f'player_one']['id'] == None:
                lobbies[lobby_id][f'player_one']['id'] = player_id
                side = "one"
            else:
                lobbies[lobby_id][f'player_two']['id'] = player_id
                side = "two"
                


            return {
                    "message" : "Успешный вход в лобби",
                    "lobby_id" : lobby_id,
                    "player_id" : player_id,
                    "role" : f"player_{side}"
                    }
        
        else:
            return None
    except KeyError:
        return None


async def lobby_status(lobby_id: str) -> dict | None:
    try:
        lobby = lobbies[lobby_id]
        return {
            "message" : "Статус лобби",
            "lobby_is_full" : lobby["lobby_is_full"],
        }
    except KeyError:
        return None
