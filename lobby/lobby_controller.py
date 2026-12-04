from fastapi import HTTPException
from lobby import lobby_repository


async def lobby_create() -> dict:
    return await lobby_repository.create_lobby()


async def lobby_join(lobby_id: str) -> dict:
    response = await lobby_repository.join_lobby(lobby_id)
    if response == None:
        raise HTTPException(status_code=400, detail="Не удалось подключиться к лобби по введенному id")
    else:
        return response

    
async def lobby_status(lobby_id: str) -> dict:
    lobby = await lobby_repository.lobby_status(lobby_id=lobby_id)
    if lobby == None:
        raise HTTPException(status_code=400, detail="Не удалось проверить статус данного лобби")
    else:
        return lobby 