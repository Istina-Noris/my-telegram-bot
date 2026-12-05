import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

# Токен берётся из переменных окружения (на BotHost он уже настроен)
BOT_TOKEN = os.getenv("9264879490:AAED6JsQ18HW7bp-AKtSKHJAvZ4jirmAPWk")

dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(f"Привет, {message.from_user.first_name}! 👋")


async def main():
    bot = Bot(token=BOT_TOKEN)
    print("Бот запущен...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())