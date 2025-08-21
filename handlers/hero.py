from aiogram import Router, types
from config import HERO_ALIASES, POSITIONS, line_emojis
import asyncio

router = Router()

# функция-заглушка для получения статистики
async def get_hero_stats(hero_alias: str):
    # Здесь вместо этого подключение к базе/парсинг
    # Структура для примера
    return {
        "overall_winrate": 52.3,
        "matches_played": 120,
        "positions": {
            1: {"winrate": 55.0, "matches": 30},
            2: {"winrate": 50.0, "matches": 40},
            3: {"winrate": 53.5, "matches": 20},
            4: {"winrate": 48.0, "matches": 15},
            5: {"winrate": 60.0, "matches": 15},
        }
    }

@router.message(lambda m: m.text.startswith("/hero"))
async def hero_command(message: types.Message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        await message.answer("Укажи имя героя после команды, например /hero abaddon")
        return

    alias = args[1].strip().lower()
    hero_name = HERO_ALIASES.get(alias)
    
    if not hero_name:
        await message.answer(f"Герой с именем '{args[1]}' не найден.")
        return

    pretty_name = hero_name.replace("_", " ").title()

    # Отправляем "ищу статистику" и сохраняем объект сообщения
    searching_msg = await message.answer(f"🔍 Ищу статистику для героя *{pretty_name}*...", parse_mode="Markdown")

    stats = await get_hero_stats(alias)

    text = [f"📊 *Показатели героя {pretty_name}*:"]
    text.append(f"🔥 Общий винрейт: *{stats['overall_winrate']}%* ({stats['matches_played']} матчей)\n")

    for pos_id, pos_name in POSITIONS.items():
        pos_stats = stats["positions"].get(pos_id)
        if pos_stats:
            emoji = line_emojis.get(pos_id, "")
            text.append(f"{emoji} *{pos_name}*: {pos_stats['winrate']}% за {pos_stats['matches']} матчей")

    # Отправляем статистику
    await message.answer("\n".join(text), parse_mode="Markdown")

    # Удаляем сообщение "ищу статистику..."
    await searching_msg.delete()
