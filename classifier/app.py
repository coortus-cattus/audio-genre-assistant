from fastapi import FastAPI, UploadFile, File
from preprocessing_mp3 import preprocess_mp3
import shutil
import tempfile
from transformers import AutoFeatureExtractor, AutoModelForAudioClassification
import torch
import torch.nn.functional as F
import numpy as np

app = FastAPI()

# Модель и процессор
model_name = "dima806/music_genres_classification"
processor = AutoFeatureExtractor.from_pretrained(model_name)
model = AutoModelForAudioClassification.from_pretrained(model_name)
model.eval()

def predict_segments(segments, sampling_rate=16000):
    all_probs = []

    for segment in segments:
        # Подготовка входа
        inputs = processor(segment, sampling_rate=sampling_rate, return_tensors="pt", padding=True)

        with torch.no_grad():
            outputs = model(**inputs)
            logits = outputs.logits
            probs = F.softmax(logits, dim=-1)

        all_probs.append(probs.numpy())

    return all_probs

#Усреднить предсказания по всем сегментами
def aggregate_predictions(all_probs, id2label):
    mean_probs = np.mean(np.vstack(all_probs), axis=0)
    predicted_id = np.argmax(mean_probs)
    return id2label[predicted_id], mean_probs


@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
        shutil.copyfileobj(file.file, tmp)
        temp_path = tmp.name

    segments = preprocess_mp3(temp_path)

    print(f"Всего сегментов: {len(segments)}")
    print(f"Форма первого сегмента: {segments[0].shape}")

    # Маппинг id → жанр из модели
    id2label = model.config.id2label

    # Сегменты, которые ты сделал через preprocess_mp3
    all_probs = predict_segments(segments)

    # Финальный жанр
    final_label, probs = aggregate_predictions(all_probs, id2label)

    print("Жанр:", final_label)
    print("Вероятности по жанрам:", probs)


    return {"filename": file.filename, "genre": final_label}