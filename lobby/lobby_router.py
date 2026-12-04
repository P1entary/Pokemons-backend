from fastapi import APIRouter
from lobby import lobby_controller
from lobby import lobby_schemas

router = APIRouter(prefix='/lobby', tags=['Lobby'])

@router.post("/create", status_code=200)
async def lobby_create():
    return await lobby_controller.lobby_create()

@router.post("/join", status_code=200)
async def lobby_join(LobbyID: lobby_schemas.LobbyID):
    return await lobby_controller.lobby_join(LobbyID.lobby_id)

@router.get("/status/{lobby_id}", status_code=200)
async def lobby_status(lobby_id: str):
    return await lobby_controller.lobby_status(lobby_id)