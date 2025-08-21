from aiogram import Router
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

router = Router()

# создаём клавиатуру с одной кнопкой
keyboard = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="йоу")]],
    resize_keyboard=True,  # чтобы кнопка была компактной
)





@router.message(lambda message: message.text == "йоу")
async def cmd_start(message: Message):
    await message.answer("ЙООООООООУ")
