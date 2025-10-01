import urllib.parse

def parse_message(message: str) -> str:
    # убираем возможные кавычки вокруг всей строки
    message = message.strip().strip('"').strip("'")

    # Разбиваем строку максимум на 3 части
    parts = message.split(", ", 2)
    data = {}

    for part in parts:
        if ":" not in part:
            continue
        key, value = part.split(":", 1)
        data[key.strip().lower()] = value.strip().strip('"')

    # filename
    if "filename" in data:
        filename = urllib.parse.unquote(data["filename"])
        track_name = filename.rsplit("/", 1)[-1]
        track_name = track_name.replace("_", " ").replace(".mp3", "")
    else:
        track_name = "Неизвестный трек"

    genre = data.get("genre", "не указан")
    recommendations = data.get("recommendations", "нет рекомендаций")

    return (
        f"Название трека: {track_name}\n"
        f"Жанр: {genre}\n"
        f"Рекомендации: {recommendations}"
    )
