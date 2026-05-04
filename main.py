import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# Берем токен из переменных окружения (безопасно)
TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.reply("Привет! Я твой бот, созданный по вайбу. Я работаю 24/7 и готов к новым задачам!")

async def main():
    print("Бот запущен и на связи...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())