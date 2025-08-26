from aiogram import Router, types
from config import POSITIONS, line_emojis, REDIS_TTL
import redis
import json
from config import REDIS_HOST, REDIS_PORT, REDIS_DB

r = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    db=REDIS_DB,
    decode_responses=True
)

router = Router()

@router.message(lambda m: m.text.startswith("/meta"))
async def meta_command(message: types.Message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        await message.answer("Укажи позицию после команды, например /meta 1")
        return

    try:
        pos_id = int(args[1].strip())
    except ValueError:
        await message.answer("Позиция должна быть числом от 1 до 5")
        return

    if pos_id not in POSITIONS:
        await message.answer("Позиция должна быть от 1 до 5")
        return

    # Достаём данные из Redis
    data_json = r.get(f"meta:{pos_id}")
    if not data_json:
        await message.answer("Данные ещё не загружены, попробуй чуть позже.")
        return

    heroes = json.loads(data_json)
    if not heroes:
        await message.answer("Нет достаточного количества матчей для этой позиции.")
        return

    # формируем топ-10
    top_10 = heroes[:10]

    text = [f"📊 *Топ-10 героев на позиции {pos_id} ({POSITIONS[pos_id]})*:"]

    for idx, hero in enumerate(top_10, start=1):
        emoji = line_emojis.get(pos_id, "")
        text.append(f"{idx}. {emoji} *{hero['name']}*: {hero['winrate']}% за {hero['matches']} матчей")

    await message.answer("\n".join(text), parse_mode="Markdown")