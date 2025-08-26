from pathlib import Path
from dotenv import load_dotenv
import os

# загружаем .env
env_path = Path(".") / ".env"
load_dotenv(dotenv_path=env_path)

# тг токен
TG_TOKEN = os.getenv("TG_TOKEN")

# редис
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
REDIS_DB = int(os.getenv("REDIS_DB", 0))
REDIS_TTL = int(os.getenv("CACHE_TTL", 3600))  # время хранения кэша в секундах

# стратз
STRATZ_API_URL = os.getenv("OPENDOTA_API_URL")
STRATZ_API_KEY = os.getenv("STRATZ_API_KEY")

# Настройки бота
COMMAND_PREFIX = ""  # префикс
MIN_MATCHES = 500 # минимальное количество матчей на герое (на данной позиции) для отображения в команде /meta

# герои
HEROES = {
    1: ["Antimage", "am", "antimage"],
    2: ["Axe", "axe"],
    3: ["Bane", "bane"],
    4: ["Bloodseeker", "bs", "bloodseeker"],
    5: ["Crystal Maiden", "cm", "crystalmaiden"],
    6: ["Drow Ranger", "drow", "drowranger"],
    7: ["Earthshaker", "earthshaker"],
    8: ["Juggernaut", "jugger", "juggernaut"],
    9: ["Mirana", "mirana"],
    10: ["Morphling", "morph", "morphling"],
    11: ["Shadow Fiend", "sf", "shadowfiend"],
    12: ["Phantom Lancer", "pl", "phantomlancer"],
    13: ["Puck", "puck"],
    14: ["Pudge", "pudge"],
    15: ["Razor", "razor"],
    16: ["Sand King", "sk", "sandking"],
    17: ["Storm Spirit", "storm", "stormspirit"],
    18: ["Sven", "sven"],
    19: ["Tiny", "tiny"],
    20: ["Vengeful Spirit", "venge", "vengeful"],
    21: ["Windrunner", "windranger", "wr"],
    22: ["Zeus", "zeus", "zuus"],
    23: ["Kunkka", "kunkka"],
    25: ["Lina", "lina"],
    26: ["Lion", "lion"],
    27: ["Shadow Shaman", "shaman", "shadowshaman"],
    28: ["Slardar", "slardar"],
    29: ["Tidehunter", "th", "tide"],
    30: ["Witch Doctor", "wd", "witchdoctor"],
    31: ["Lich", "lich"],
    32: ["Riki", "riki"],
    33: ["Enigma", "enigma"],
    34: ["Tinker", "tinker"],
    35: ["Sniper", "sniper"],
    36: ["Necrolyte", "necrophos", "necro", "necr"],
    37: ["Warlock", "warlock"],
    38: ["Beastmaster", "beastmaster"],
    39: ["Queen of Pain", "qop", "akasha", "queenofpain"],
    40: ["Venomancer", "veno", "venomancer"],
    41: ["Faceless Void", "fv", "facelessvoid"],
    42: ["Wraith King", "wk", "wraithking", "skeletonking"],
    43: ["Death Prophet", "dp", "prophet", "deathprophet"],
    44: ["Phantom Assassin", "pa", "phantomassassin"],
    45: ["Pugna", "pugna"],
    46: ["Templar Assassin", "ta", "templar", "templarassassin"],
    47: ["Viper", "viper"],
    48: ["Luna", "luna"],
    49: ["Dragon Knight", "dk", "dragonknight"],
    50: ["Dazzle", "dazzle"],
    51: ["Clockwerk", "rattletrap", "clockwerk"],
    52: ["Leshrac", "leshrac"],
    53: ["Nature's Prophet", "np", "furion", "naturesprophet"],
    54: ["Lifestealer", "ls", "naix", "lifestealer"],
    55: ["Dark Seer", "ds", "darkseer"],
    56: ["Clinkz", "clinkz"],
    57: ["Omniknight", "omni", "omniknight"],
    58: ["Enchantress", "ench", "enchantress"],
    59: ["Huskar", "huskar"],
    60: ["Night Stalker", "ns", "nightstalker"],
    61: ["Broodmother", "brood", "broodmother"],
    62: ["Bounty Hunter", "bh", "bounty", "bountyhunter"],
    63: ["Weaver", "weaver"],
    64: ["Jakiro", "jakiro"],
    65: ["Batrider", "bat", "batrider"],
    66: ["Chen", "chen"],
    67: ["Spectre", "spectre"],
    68: ["Ancient Apparition", "aa", "apparition", "ancientapparition"],
    69: ["Doom", "doom"],
    70: ["Ursa", "ursa"],
    71: ["Spirit Breaker", "bara", "spiritbreaker"],
    72: ["Gyrocopter", "gyro", "gyrocopter"],
    73: ["Alchemist", "alch", "alche", "alc", "alchemist"],
    74: ["Invoker", "invoker"],
    75: ["Silencer", "silencer"],
    76: ["Outworld Devourer", "od", "outworlddestroyer", "obsidiandestroyer"],
    77: ["Lycan", "lycan"],
    78: ["Brewmaster", "brew", "brewmaster"],
    79: ["Shadow Demon", "sd", "shadowdemon"],
    80: ["Lone Druid", "ld", "lonedruid"],
    81: ["Chaos Knight", "ck", "chaosknight"],
    82: ["Meepo", "meepo"],
    83: ["Treant Protector", "treant", "treantprotector"],
    84: ["Ogre Magi", "ogre", "ogremagi"],
    85: ["Undying", "undying"],
    86: ["Rubick", "rubick"],
    87: ["Disruptor", "disruptor"],
    88: ["Nyx Assassin", "nyx", "nyxassassin"],
    89: ["Naga Siren", "naga", "nagasiren"],
    90: ["Keeper of the Light", "kotl", "keeper", "keeperofthelight"],
    91: ["Io", "wisp", "io"],
    92: ["Visage", "visage"],
    93: ["Slark", "slark"],
    94: ["Medusa", "medusa"],
    95: ["Troll Warlord", "trollwarlord"],
    96: ["Centaur Warrunner", "cent", "centaurwarrunner", "centaur"],
    97: ["Magnus", "magnus"],
    98: ["Timbersaw", "timber", "timbersaw"],
    99: ["Bristleback", "bb", "bristle", "bristleback"],
    100: ["Tusk", "tusk"],
    101: ["Skywrath Mage", "sky", "skymage", "skywrathmage"],
    102: ["Abaddon", "aba", "abaddon"],
    103: ["Elder Titan", "elder", "titan", "eldertitan"],
    104: ["Legion Commander", "lc", "legion", "legioncommander"],
    105: ["Techies", "techies"],
    106: ["Ember Spirit", "ember", "emberspirit"],
    107: ["Earth Spirit", "earthspirit"],
    108: ["Underlord", "underlord"],
    109: ["Terrorblade", "tb", "terrorblade"],
    110: ["Phoenix", "phoenix"],
    111: ["Oracle", "oracle"],
    112: ["Winter Wyvern", "ww", "winter", "wyvern", "winterwyvern"],
    113: ["Arc Warden", "arc", "aw", "arcwarden"],
    114: ["Monkey King", "monkey", "mk", "monkeyking"],
    119: ["Dark Willow", "dw", "darkwillow"],
    120: ["Pangolier", "pango", "pangolier"],
    121: ["Grimstroke", "grim", "grimstroke"],
    123: ["Hoodwink", "hood", "hoodwink"],
    126: ["Void Spirit", "vs", "void", "voidspirit"],
    128: ["Snapfire", "snap", "snapfire"],
    129: ["Mars", "mars"],
    131: ["Ringmaster", "ring", "ringmaster"],
    135: ["Dawnbreaker", "db", "dawnbreaker"],
    136: ["Marci", "marci"],
    137: ["Primal Beast", "pb", "primalbeast"],
    138: ["Muerta", "muerta"],
    145: ["Kez", "kez"],
}


# алиасы для поиска
HERO_ALIASES = {}
for hero_id, aliases in HEROES.items():
    for alias in aliases:
        HERO_ALIASES[alias.lower()] = hero_id


# позиции для вывода
POSITIONS = {
    1: "Легкая линия",
    2: "Центральная линия",
    3: "Сложная линия",
    4: "Поддержка 4",
    5: "Поддержка 5",
}

# смайлики для позиций
line_emojis = {
    1: "🌞",
    2: "🧠",
    3: "💪",
    4: "🤝",
    5: "🤲",
}
