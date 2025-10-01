from fastapi import FastAPI, UploadFile, File
import aiohttp

app = FastAPI()

CLASSIFIER_URL = "http://classifier:8000/predict"
LLM_URL = "http://llm:8000/recommend"

@app.get("/ping")
async def ping():
    return {"status": "OK"}

@app.post("/classify")
async def classify(file: UploadFile = File(...)):
    file_bytes = await file.read()

    #Отправляем mp3 в классификатор
    data = aiohttp.FormData()
    data.add_field("file", file_bytes, filename=file.filename, content_type="audio/mpeg")

    async with aiohttp.ClientSession() as session:
        async with session.post(CLASSIFIER_URL, data=data) as resp:
            classifier_result = await resp.json()
            genre = classifier_result.get("genre", "unknown")

        # Запрашиваем рекомендации у LLM
        async with session.post(
            LLM_URL,
            json={
                "genre": genre,
                "track_title": file.filename
            }
        ) as resp:
            recommendations_text = await resp.text()

        return f"filename: {file.filename}, genre: {genre}, recommendations: {recommendations_text}"


        


