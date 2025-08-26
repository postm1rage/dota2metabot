import requests
import redis
import json
from config import REDIS_HOST, REDIS_PORT, REDIS_DB, HEROES, STRATZ_API_KEY, REDIS_TTL

r = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    db=REDIS_DB,
    decode_responses=True  # чтобы строки, а не байты возвращались
)

MIN_MATCHES = 300

URL = "https://api.stratz.com/graphql"
HEADERS = {
    "Authorization": f"Bearer {STRATZ_API_KEY}",
    "Content-Type": "application/json",
    "User-Agent": "STRATZ_API",
}


def fetch_and_cache_stats():
    """
    Загружает данные по всем героям и позициям из Stratz,
    фильтрует и сохраняет в Redis в новом формате:
    - hero:{hero_id} -> {
        name,
        total_matches,
        total_winrate,
        rank_by_position,
        positions: {pos_id: {"matches": x, "winrate": y}}
      }
    - meta:{pos_id} -> топ-10 героев по винрейту на позиции
    """
    stats = {}  # {hero_id: {pos_id: {"matches": x, "winrate": y}}}

    # 1. Собираем все данные с Stratz
    for pos_id in [1, 2, 3, 4, 5]:
        hero_ids = list(HEROES.keys())
        query = f"""
        query HeroStats {{
          heroStats {{
            stats (
              heroIds: [{",".join(map(str, hero_ids))}],
              bracketBasicIds: [DIVINE_IMMORTAL],
              positionIds: [POSITION_{pos_id}]
            ) {{
              heroId
              position
              matchCount
              winCount
            }}
          }}
        }}
        """
        resp = requests.post(URL, json={"query": query}, headers=HEADERS)
        if resp.status_code != 200:
            raise Exception(f"Stratz API error {resp.status_code}: {resp.text}")
        data = resp.json()["data"]["heroStats"]["stats"]

        for row in data:
            hero_id = row["heroId"]
            matches = row["matchCount"]
            wins = row["winCount"]

            if matches == 0:
                continue

            winrate = round((wins / matches) * 100, 1)

            if hero_id not in stats:
                stats[hero_id] = {}
            stats[hero_id][pos_id] = {
                "matches": matches,
                "winrate": winrate,
            }

    # 2. Формируем кэш для каждого героя
    for hero_id, pos_data in stats.items():
        total_matches = sum(v["matches"] for v in pos_data.values())
        if total_matches == 0:
            continue
        # общий винрейт с учётом всех матчей
        total_wins = sum(v["matches"] * v["winrate"] / 100 for v in pos_data.values())
        total_winrate = round((total_wins / total_matches) * 100, 1)

        # позиции по винрейту (учитываем MIN_MATCHES)
        valid_positions = {p: v for p, v in pos_data.items() if v["matches"] >= MIN_MATCHES}
        rank_by_position = sorted(
            valid_positions.items(),
            key=lambda x: x[1]["winrate"],
            reverse=True
        )
        position_rank = {p: i + 1 for i, (p, _) in enumerate(rank_by_position)}

        # структура для Redis
        hero_cache = {
            "name": HEROES[hero_id][0],
            "total_matches": total_matches,
            "total_winrate": total_winrate,
            "rank_by_position": position_rank,
            "positions": pos_data,
        }

        r.setex(f"hero:{hero_id}", REDIS_TTL, json.dumps(hero_cache))

    # 3. Формируем топ-10 для каждой позиции
    for pos_id in [1, 2, 3, 4, 5]:
        heroes_pos = []
        for hero_id, pos_data in stats.items():
            if pos_id not in pos_data:
                continue
            matches = pos_data[pos_id]["matches"]
            if matches < MIN_MATCHES:
                continue
            heroes_pos.append({
                "heroId": hero_id,
                "name": HEROES[hero_id][0],
                "winrate": pos_data[pos_id]["winrate"],
                "matches": matches,
            })
        heroes_pos.sort(key=lambda x: x["winrate"], reverse=True)
        r.setex(f"meta:{pos_id}", REDIS_TTL, json.dumps(heroes_pos[:10]))

    return True
