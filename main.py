from aiogram import Bot, Dispatcher, types
import logging

from handlers.start import router as start_router
from aiogram.filters import CommandStart
from aiogram.types import Message
from config import TG_TOKEN
import asyncio

# для бота
bot = Bot(TG_TOKEN)
dp = Dispatcher()

# роутеры для команд
dp.include_router(start_router)



async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Exit")
