import asyncio
import logging
import os
from datetime import datetime
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message

# Загрузка переменных из .env файла
load_dotenv()

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# Получение токена из переменной окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("Переменная окружения BOT_TOKEN не установлена!")

# Создание экземпляров бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

def get_greeting_by_time():
    """Определяет приветствие в зависимости от времени суток"""
    current_hour = datetime.now().hour
    
    if 5 <= current_hour < 12:
        return "Доброе утро"
    elif 12 <= current_hour < 17:
        return "Добрый день"
    elif 17 <= current_hour < 22:
        return "Добрый вечер"
    else:
        return "Доброй ночи"

@dp.message(Command("start"))
async def start_handler(message: Message):
    """Обработчик команды /start"""
    user_name = message.from_user.first_name or "Пользователь"
    greeting = get_greeting_by_time()
    
    response_text = f"{greeting}, {user_name}!"
    await message.answer(response_text)

async def main():
    """Основная функция для запуска бота"""
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())