from aiogram import Router
from aiogram.types import Message, KeyboardButton, ReplyKeyboardMarkup

router = Router()


@router.message(lambda message: message.text == "/start")
async def cmd_start(message: Message):
    await message.answer("Привет! Нажми кнопку ниже.", reply_markup=keyboard)


# создаём кнопки
button_yoo = KeyboardButton(text="йоу")
button_help = KeyboardButton(text="/help")
button_check = KeyboardButton(text="/about")


# клавиатура, которая будет постоянно показываться\
keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [button_yoo],                 # первая строка
        [button_help, button_check],      # вторая строка
    ],
    resize_keyboard=True
)
