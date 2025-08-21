from aiogram import Router
from aiogram.types import Message
from config import HERO_ALIASES, POSITIONS

router = Router()

@router.message(lambda message: message.text and message.text.startswith("/hero"))
async def cmd_hero(message: Message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        await message.answer("Укажи героя: /hero abaddon")
        return

    hero_input = args[1].lower().replace(" ", "")
    hero = HERO_ALIASES.get(hero_input)

    if not hero:
        await message.answer(f"Героя '{args[1]}' нет в базе.")
        return

    await message.answer(f"Ищу статистику для героя {hero}...")
