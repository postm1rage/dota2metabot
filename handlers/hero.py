from aiogram import Router, types
from config import (
    HERO_ALIASES,
    HEROES,
    POSITIONS,
    line_emojis,
    REDIS_HOST,
    REDIS_PORT,
    REDIS_DB,
)
import redis
import json

router = Router()

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB, decode_responses=True)


@router.message(lambda m: m.text.startswith("/hero"))
async def hero_command(message: types.Message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        await message.answer("Укажи имя героя после команды, например /hero abaddon")
        return

    alias = args[1].strip().lower()
    hero_id = HERO_ALIASES.get(alias)

    if not hero_id:
        await message.answer(f"Герой с именем '{args[1]}' не найден.")
        return

    pretty_name = HEROES[hero_id][0]

    searching_msg = await message.answer(
        f"🔍 Ищу статистику для героя *{pretty_name}*...", parse_mode="Markdown"
    )

    # Берём кэш героя
    data_json = r.get(f"hero:{hero_id}")
    if not data_json:
        await searching_msg.edit_text(
            f"❌ Статистика для героя *{pretty_name}* ещё не загружена.",
            parse_mode="Markdown",
        )
        return

    stats = json.loads(data_json)

    total_matches = sum(pos["matches"] for pos in stats["positions"].values())
    if total_matches == 0:
        overall_winrate = 0
    else:
        overall_wins = sum(
            pos["winrate"] * pos["matches"] / 100 for pos in stats["positions"].values()
        )
        overall_winrate = round((overall_wins / total_matches) * 100, 1)

    main_pos = stats.get("main_position")
    meta_rank = stats.get("meta_rank")

    text = [
        f"📊 *Показатели героя {pretty_name}*:",
        f"🔥 Общий винрейт: {overall_winrate}% ({total_matches} матчей)",
        f"🎯 Основная позиция: {POSITIONS.get(main_pos, 'неизвестно')}\n",
    ]

    for pos_id, pos_name in POSITIONS.items():
        pos_stats = stats["positions"].get(
            str(pos_id)
        )  # ключи в Redis хранятся как строки
        emoji = line_emojis.get(pos_id, "")
        if pos_stats:
            rank_str = (
                f" (топ {pos_stats.get('meta_rank')})"
                if pos_stats.get("meta_rank")
                else ""
            )
            text.append(
                f"{emoji} *{pos_name}*: {pos_stats['winrate']}% за {pos_stats['matches']} матчей{rank_str}"
            )
        else:
            text.append(f"{emoji} *{pos_name}*: 0% за 0 матчей")

    await searching_msg.edit_text("\n".join(text), parse_mode="Markdown")
