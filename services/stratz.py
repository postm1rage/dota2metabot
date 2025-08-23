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

MIN_MATCHES = 30

URL = "https://api.stratz.com/graphql"
HEADERS = {
    "Authorization": f"Bearer {STRATZ_API_KEY}",
    "Content-Type": "application/json",
    "User-Agent": "STRATZ_API",
}


def fetch_and_cache_stats():
    """
    Загружает данные по всем героям и позициям из Stratz,
    фильтрует и сохраняет в Redis.
    """
    hero_ids = list(HEROES.keys())
    position_ids = [1, 2, 3, 4, 5]

    query = f"""
    query HeroStats {{
      heroStats {{
        stats (
          heroIds: [{",".join(map(str, hero_ids))}],
          bracketBasicIds: [DIVINE_IMMORTAL],
          positionIds: [{",".join(map(str, position_ids))}]
        )
        {{
          heroId
          positionId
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

    # нормализуем данные: {heroId: {posId: {"winrate": x, "matches": y}}}
    stats = {}

    for row in data:
        hero_id = row["heroId"]
        pos_id = row["positionId"]
        matches = row["matchCount"]
        wins = row["winCount"]

        if hero_id not in stats:
            stats[hero_id] = {}

        if matches == 0:
            continue

        winrate = round((wins / matches) * 100, 1)

        stats[hero_id][pos_id] = {
            "matches": matches,
            "winrate": winrate,
        }

    # фильтрация и сохранение в Redis
    # для команды /meta будем хранить meta:{posId} -> json список героев
    for pos_id in position_ids:
        heroes_pos = []
        for hero_id, pos_data in stats.items():
            if pos_id not in pos_data:
                continue
            matches = pos_data[pos_id]["matches"]
            if matches < MIN_MATCHES:
                continue
            heroes_pos.append({
                "heroId": hero_id,
                "name": HEROES[hero_id][0],  # красиво с большой буквы
                "winrate": pos_data[pos_id]["winrate"],
                "matches": matches,
            })

        # сортировка по винрейту
        heroes_pos.sort(key=lambda x: x["winrate"], reverse=True)

        # кладём в редис
        r.setex(f"meta:{pos_id}", REDIS_TTL, json.dumps(heroes_pos))

    # для команды /hero сохраним весь словарь
    r.setex("heroes_stats", REDIS_TTL, json.dumps(stats))

    return True