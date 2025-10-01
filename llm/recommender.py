import os
from groq import Groq

# берём API-ключ из окружения
print("GROQ_API_KEY внутри контейнера:", os.getenv("GROQ_API_KEY")[:5], "...")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# инициализируем клиента
client = Groq(api_key=GROQ_API_KEY)

MODEL = "gemma2-9b-it"

def ask_llm(track_title: str, genre: str) -> str:
    prompt = f"""
Ты музыкальный ассистент. У тебя есть трек {track_title} и жанр "{genre}". 
Если настоящий жанр трека не совпадает с предоставленным, сообщи: "Жанр трека не совпадает с предоставленным" и дай рекомендации под указанный жанр.

Правила рекомендаций:
- если жанр Rock, то 2–3 похожие группы или композиции
- если жанр Pop, то популярных исполнителей
- если жанр Hip-hop, то плейлист или артистов
- если жанр Classical, то интересный факт про композитора или произведение
- если жанр Jazz, то расслабляющий плейлист для вечера
- если жанр Electro, то фестивали или топовых диджеев
- если жанр Disco, то артисты или хиты 70–80-х
- если жанр Blues, то классики жанра
- если жанр Country, то артисты в жанре
- если жанр Reggae, то исполнители этого стиля
- если жанр Metal, то группы этого жанра

Выводи рекомендации в виде текста, кратко и через запятую, без лишних символов или объяснений.
"""


    try:
        completion = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            max_completion_tokens=512,
            top_p=1,
            stream=False,
        )

        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"No recommendations available. Error: {str(e)}"
