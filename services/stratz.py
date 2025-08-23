import requests
from config import STRATZ_API_KEY, HEROES

headers = {
    "Authorization": f"Bearer {STRATZ_API_KEY}",
    "Content-Type": "application/json",
    "User-Agent": "STRATZ_API",
}

url = "https://api.stratz.com/graphql"

# позиции, которые нужно пройти
POSITIONS = ["POSITION_1", "POSITION_2", "POSITION_3", "POSITION_4", "POSITION_5"]


def fetch_hero_stats():
    hero_ids_list = list(HEROES.keys())
    hero_ids_str = "[" + ",".join(map(str, hero_ids_list)) + "]"

    for pos in POSITIONS:
        query = f"""
        query HeroStats {{
          heroStats {{
            stats (
              heroIds: {hero_ids_str}
              bracketBasicIds: [DIVINE_IMMORTAL]
              positionIds: [{pos}]
            )
            {{
              heroId
              time
              matchCount
              winCount
            }}
          }}
        }}
        """

        response = requests.post(url, json={"query": query}, headers=headers)

        if response.status_code == 200:
            data = response.json()
            stats = data["data"]["heroStats"]["stats"]

            print(f"=== {pos} ===")
            for s in stats:
                print(
                    f"Hero {s['heroId']} | "
                    f"Wins: {s['winCount']}/{s['matchCount']}"
                )
            print()
        else:
            print(f"Request failed for {pos}: {response.status_code}")
            print(response.text)


if __name__ == "__main__":
    fetch_hero_stats()