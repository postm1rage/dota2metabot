import requests
import redis
import json
from config import (
    REDIS_HOST,
    REDIS_PORT,
    REDIS_DB,
    HEROES,
    STRATZ_API_KEY,
    REDIS_TTL,
    MIN_MATCHES,
)

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB, decode_responses=True)

URL = "https://api.stratz.com/graphql"
HEADERS = {
    "Authorization": f"Bearer {STRATZ_API_KEY}",
    "Content-Type": "application/json",
    "User-Agent": "STRATZ_API",
}


def fetch_and_cache_stats():
    stats = {}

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
            winrate = round((wins / matches) * 100, 1) if matches else 0
            stats.setdefault(hero_id, {})[pos_id] = {
                "matches": matches,
                "winrate": winrate,
            }

    # формируем кэш
    for hero_id, pos_data in stats.items():
        total_matches = sum(v["matches"] for v in pos_data.values())
        total_wins = sum(v["matches"] * v["winrate"] / 100 for v in pos_data.values())
        total_winrate = (
            round((total_wins / total_matches) * 100, 1) if total_matches else 0
        )
        main_position = (
            max(pos_data.items(), key=lambda x: x[1]["matches"])[0]
            if pos_data
            else None
        )

        # топ героя в мете (по любой позиции с MIN_MATCHES)
        rank_by_position = {}
        for pos_id in [1, 2, 3, 4, 5]:
            heroes_pos = [
                (h_id, h_pos_data[pos_id]["winrate"])
                for h_id, h_pos_data in stats.items()
                if pos_id in h_pos_data and h_pos_data[pos_id]["matches"] >= MIN_MATCHES
            ]
            heroes_pos.sort(key=lambda x: x[1], reverse=True)
            for rank, (h_id, _) in enumerate(heroes_pos, start=1):
                if h_id == hero_id:
                    rank_by_position[pos_id] = rank
                    break

        hero_cache = {
            "name": HEROES[hero_id][0],
            "total_matches": total_matches,
            "total_winrate": total_winrate,
            "main_position": main_position,
            "positions": pos_data,
            "meta_rank": min(rank_by_position.values()) if rank_by_position else None,
        }

        r.setex(f"hero:{hero_id}", REDIS_TTL, json.dumps(hero_cache))

    # топ-10 по каждой позиции
    for pos_id in [1, 2, 3, 4, 5]:
        heroes_pos = []
        for h_id, h_pos_data in stats.items():
            if pos_id in h_pos_data and h_pos_data[pos_id]["matches"] >= MIN_MATCHES:
                heroes_pos.append(
                    {
                        "heroId": h_id,
                        "name": HEROES[h_id][0],
                        "winrate": h_pos_data[pos_id]["winrate"],
                        "matches": h_pos_data[pos_id]["matches"],
                    }
                )
        heroes_pos.sort(key=lambda x: x["winrate"], reverse=True)
        r.setex(f"meta:{pos_id}", REDIS_TTL, json.dumps(heroes_pos[:10]))

    return True
