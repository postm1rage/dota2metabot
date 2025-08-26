import asyncio
import logging
from aiogram import Bot, Dispatcher
from handlers import routers
from config import TG_TOKEN
from services.stratz import fetch_and_cache_stats

bot = Bot(TG_TOKEN)
dp = Dispatcher()

# Регистрируем все роутеры
for router in routers:
    dp.include_router(router)


async def periodic_cache_update():
    await asyncio.sleep(3600)  # ждем час, перед тем как обновить
    while True:
        try:
            await asyncio.to_thread(fetch_and_cache_stats)
            print("✅ Кэш Redis обновлён (ежечасно)")
        except Exception as e:
            print(f"Ошибка при обновлении кэша: {e}")
        await asyncio.sleep(3600)  # 1 час


async def startup_cache():
    try:
        await asyncio.to_thread(fetch_and_cache_stats)
        print("✅ Кэш Redis обновлён при старте бота")
    except Exception as e:
        print(f"Ошибка при обновлении кэша при старте: {e}")


async def main():
    # обновляем кэш перед запуском бота
    await startup_cache()
    asyncio.create_task(periodic_cache_update())
    # запускаем polling
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Exit")
