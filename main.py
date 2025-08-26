import asyncio
import logging
from aiogram import Bot, Dispatcher, BaseMiddleware
from aiogram.types import Message, Update
from handlers import routers
from config import TG_TOKEN
from services.stratz import fetch_and_cache_stats

bot = Bot(TG_TOKEN)
dp = Dispatcher()

# === Middleware для логирования сообщений ===
class LoggingMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        # извлечь Message из event (он может быть Update или Message)
        msg = None
        if isinstance(event, Message):
            msg = event
        elif isinstance(event, Update) and getattr(event, "message", None):
            msg = event.message

        if msg:
            user = msg.from_user
            user_id = user.id
            username = f"@{user.username}" if user.username else user.full_name
            text = msg.text or getattr(msg, "caption", "") or ""
            logging.info(f"User {user_id} ({username}) sent: {text}")

        return await handler(event, data)

# Регистрируем все роутеры
for router in routers:
    dp.include_router(router)

# Подключаем middleware
dp.update.middleware(LoggingMiddleware())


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
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Exit")
