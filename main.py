from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Retro Arcade API", version="1.0")

# List of allowed origins
origins = [
    "http://localhost:3000",
    "https://your-frontend-domain.com",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



class ScoreCreate(BaseModel):
    player_name: str
    game_slug: str
    score: int


scores = [
    {"player_name": "Ace", "game_slug": "pac-man", "score": 100},
    {"player_name": "Max", "game_slug": "space-invaders", "score": 95},
    {"player_name": "Leo", "game_slug": "galaga", "score": 90},
]


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.post("/scores")
async def create_score(score: ScoreCreate):
    scores.append(score.dict())
    return {
        "message": "score saved",
        "score": score
    }


@app.get("/scores")
async def get_scores():
    return {"scores": scores}
