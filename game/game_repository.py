from lobby import lobby_repository
from pokemon.pokemon_schemas import Pokemon

lobbies = lobby_repository.lobbies




async def update_pokemons(lobby_id: str, pokemon_1: Pokemon, pokemon_2: Pokemon, move: bool) -> bool:
    try:
        lobbies[lobby_id]['player_one']['pokemon'] = pokemon_1
        lobbies[lobby_id]['player_two']['pokemon'] = pokemon_2

        if move == 0:
            lobbies[lobby_id]['current_move'] = 'player_one'
        else:
            lobbies[lobby_id]['current_move'] = 'player_two'

        lobbies[lobby_id]['is_started'] = True

        return True
    except KeyError:
        return False


async def get_lobby(lobby_id: str) -> dict | None:
    try:
        return lobbies[lobby_id]
    except KeyError:
        return None



def next_move(lobby_id: str) -> bool:
    try:
        now = lobbies[lobby_id]['current_move']
        if now == 'player_one':
            lobbies[lobby_id]['current_move'] = 'player_two'
        if now == 'player_two':
            lobbies[lobby_id]['current_move'] = 'player_one'

        return True
    except:
        return False