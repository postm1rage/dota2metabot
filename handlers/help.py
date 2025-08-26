from aiogram import Router
from aiogram.types import Message

router = Router()

@router.message(lambda m: m.text == "/help")
async def cmd_help(message: Message):
    text = (
        "🤖 *Команды бота:*\n\n"
        "/start — запустить бота\n"
        "йоу — ЙОООООООООУ\n"
        "/help — список команд\n"
        "/about — информация о боте\n\n"
        "📊 *Dota 2 функции:*\n"
        "/meta <1-5> — топ-10 героев для роли (1-5)\n"
        "/hero <имя> — статистика по герою\n\n"
    )
    await message.answer(text, parse_mode="Markdown")