from fastapi import FastAPI
from pydantic import BaseModel
from recommender import ask_llm

app = FastAPI()

class GenreRequest(BaseModel):
    genre: str
    track_title: str | None = None

@app.post("/recommend")
async def recommend(request: GenreRequest):

    result = ask_llm(request.track_title or "", request.genre)
    print("результат работы llm: ", result)
    return result
