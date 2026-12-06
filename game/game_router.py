from fastapi import APIRouter
from game import game_controller, game_schemas

router = APIRouter(prefix='/game', tags=['Game'])

@router.post("/{lobby_id}/start")
async def game_start(lobby_id: str):
    return await game_controller.game_start(lobby_id)

@router.post("/{lobby_id}/leave")
async def game_leave(lobby_id: str, player_id: str):
    return await game_controller.game_leave(lobby_id, player_id)

@router.post("/{lobby_id}/action")
async def game_action(lobby_id: str, Action: game_schemas.Action):
    return await game_controller.game_action(lobby_id, Action.action, Action.player_id)

@router.get("/{lobby_id}/status")
async def game_status(lobby_id: str):
    return await game_controller.game_status(lobby_id)