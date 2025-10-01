import os
import json
import aiohttp
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardRemove
from dotenv import load_dotenv
import asyncio
from utils import parse_message


load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

COORDINATOR_URL = "http://coordinator:8000/classify"

@dp.message(Command(commands=["start"]))
async def cmd_start(message: Message):
    await message.answer(
        "Привет! Отправь аудио, и отправлю сообщение с классификацией и рекомендациями."
    )

@dp.message(F.audio)
async def handle_audio(message: Message):
    await message.answer("Получил аудио, отправляю на классификацию...")

    # Скачиваем аудио
    file_info = await bot.get_file(message.audio.file_id)
    file_bytes = await bot.download_file(file_info.file_path)

        # Отправляем на coordinator
    async with aiohttp.ClientSession() as session:
        data = aiohttp.FormData()
        data.add_field(
            "file",
            file_bytes,
            filename=message.audio.file_name or "audio.mp3",
        )
        async with session.post(COORDINATOR_URL, data=data) as resp:
            result_text = await resp.text()

    # Отправляем текст в чат
    await message.answer(parse_message(result_text), reply_markup=ReplyKeyboardRemove())

if __name__ == "__main__":
    asyncio.run(dp.start_polling(bot))
