from aiogram import Router
from aiogram.types import Message

router = Router()

@router.message(lambda message: message.text == "/about")
async def cmd_about(message: Message):
    text = (
        "🤖 *Dota 2 Meta Bot*\n\n"
        "Создан для практики работы с `Aiogram` и `Redis`.\n"
        "Автор: Илья / postm1rage.\n"
        "Telegram: @postm1rage\n"
        "GitHub: https://github.com/postm1rage\n"
        "Функции: /help\n\n"
    )
    await message.answer(text, parse_mode="Markdown")