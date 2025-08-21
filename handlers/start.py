from aiogram import Router
from aiogram.types import Message

router = Router()


@router.message(lambda message: message.text == "йоу")
async def cmd_start(message: Message):
    await message.answer("ЙООООООООУ")
