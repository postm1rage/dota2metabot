from aiogram import Router
from aiogram.types import Message

router = Router()

@router.message(lambda message: message.text == "")
async def cmd_help(message: Message):
    await message.answer("ЙООООООООУ")
