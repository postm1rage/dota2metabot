from aiogram import Router
from aiogram.types import Message
from handlers.yo import keyboard

router = Router()


@router.message(lambda message: message.text == "/start")
async def cmd_start(message: Message):
    await message.answer("Привет! Нажми кнопку ниже.", reply_markup=keyboard)
