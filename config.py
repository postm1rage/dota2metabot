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
STRATZ_API_URL = os.getenv("OPENDOTA_API_URL")  # хз нахуя
STRATZ_API_KEY = os.getenv("STRATZ_API_KEY")

# Настройки бота
COMMAND_PREFIX = ""  # префикс

# герои
HEROES = {
    "abaddon": ["aba"],
    "alchemist": ["alc", "alch"],
    "ancientapparition": ["aa"],
    "antimage": ["am"],
    "arcwarden": ["arc", "aw"],
    "axe": [],
    "bane": [],
    "batrider": ["bat"],
    "beastmaster": ["bm"],
    "bloodseeker": ["bs"],
    "bountyhunter": ["bh"],
    "brewmaster": ["brew"],
    "bristleback": ["bb"],
    "broodmother": ["brood"],
    "centaurwarrunner": ["centaur", "cent"],
    "chaosknight": ["ck"],
    "chen": [],
    "clinkz": [],
    "clockwerk": ["clock"],
    "crystalmaiden": ["cm"],
    "darkseer": ["ds"],
    "darkwillow": ["dw"],
    "dawnbreaker": ["db"],
    "dazzle": [],
    "deathprophet": ["dp"],
    "disruptor": [],
    "doom": [],
    "dragonknight": ["dk"],
    "drowranger": ["drow"],
    "earthspirit": ["es"],
    "earthshaker": ["shaker", "earth"],
    "eldertitan": ["et", "elder"],
    "emberspirit": ["ember"],
    "enchantress": ["ench"],
    "enigma": [],
    "facelessvoid": ["fv"],
    "grimstroke": ["grim"],
    "gyrocopter": ["gyro"],
    "hoodwink": ["hood"],
    "huskar": [],
    "invoker": ["inv"],
    "io": ["wisp"],
    "jakiro": [],
    "juggernaut": ["jugg"],
    "kez": ["kez"],
    "keeperofthelight": ["kotl"],
    "kunkka": [],
    "legioncommander": ["lc"],
    "leshrac": ["lesh"],
    "lich": [],
    "lifestealer": ["ls", "naix"],
    "lina": [],
    "lion": [],
    "lonedruid": ["ld"],
    "luna": [],
    "lycan": [],
    "magnus": [],
    "marci": [],
    "mars": [],
    "medusa": [],
    "meepo": [],
    "mirana": [],
    "monkeyking": ["mk"],
    "morphling": ["morph"],
    "muerta": [],
    "nagasiren": ["naga"],
    "naturesprophet": ["np", "furion"],
    "necrophos": ["necro", "necr"],
    "nightstalker": ["ns"],
    "nyxassassin": ["nyx"],
    "ogremagi": ["ogre"],
    "omniknight": ["omni"],
    "oracle": [],
    "outworlddestroyer": ["od"],
    "pangolier": ["pango"],
    "phantomassassin": ["pa"],
    "phantomlancer": ["pl"],
    "phoenix": [],
    "primalbeast": ["pb"],
    "puck": [],
    "pudge": [],
    "pugna": [],
    "queenofpain": ["qop"],
    "razor": [],
    "riki": [],
    "ringmaster": ["ring"],
    "rubick": [],
    "sandking": ["sk"],
    "shadowdemon": ["sd", "shd"],
    "shadowfiend": ["sf"],
    "shadowshaman": ["shaman"],
    "silencer": [],
    "skywrathmage": ["sky"],
    "slardar": [],
    "slark": [],
    "snapfire": ["snap"],
    "sniper": [],
    "spectre": [],
    "spiritbreaker": ["sb", "bara"],
    "stormspirit": ["storm"],
    "sven": [],
    "techies": [],
    "templarassassin": ["ta"],
    "terrorblade": ["tb"],
    "tidehunter": ["tide", "th"],
    "timbersaw": ["timber"],
    "tinker": [],
    "tiny": [],
    "treantprotector": ["treant"],
    "trollwarlord": ["troll"],
    "tusk": [],
    "underlord": ["pitlord"],
    "undying": [],
    "ursa": [],
    "vengefulspirit": ["venge"],
    "venomancer": ["veno"],
    "viper": [],
    "visage": [],
    "voidspirit": ["vs", "void"],
    "warlock": [],
    "weaver": [],
    "windranger": ["wr"],
    "winterwyvern": ["ww"],
    "witchdoctor": ["wd"],
    "wraithking": ["wk"],
    "zeus": [],
}

HERO_ALIASES = {}
for hero, aliases in HEROES.items():
    HERO_ALIASES[hero] = hero
    for alias in aliases:
        HERO_ALIASES[alias] = hero

# позиции для вывода
POSITIONS = {
    1: "Центральная линия",
    2: "Лёгкая линия",
    3: "Сложная линия",
    4: "Поддержка 1",
    5: "Поддержка 2",
}
