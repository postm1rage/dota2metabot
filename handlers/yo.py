from aiogram import Router
from aiogram.types import Message

router = Router()

@router.message(lambda message: message.text == "йоу")
async def cmd_yo(message: Message):
    await message.answer("ЙООООООООУ")
