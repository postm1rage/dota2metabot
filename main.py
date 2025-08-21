from aiogram import Bot, Dispatcher, types
import logging

from handlers import routers
from aiogram.filters import CommandStart
from aiogram.types import Message
from config import TG_TOKEN
import asyncio

# для бота
bot = Bot(TG_TOKEN)
dp = Dispatcher()

# Регистрируем все роутеры из папки handlers
for router in routers:
    dp.include_router(router)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Exit")
