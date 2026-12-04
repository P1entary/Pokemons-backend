from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from game import game_router
from lobby import lobby_router

app = FastAPI(title="Pokemon Game")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://p1entary.github.io"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(lobby_router.router)
app.include_router(game_router.router)
@app.get("/")
def read_root():
    return {"message" : "Документаци на /docs"}