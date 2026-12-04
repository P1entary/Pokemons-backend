from pydantic import BaseModel

class Action(BaseModel):
    action: str
    player_id: str