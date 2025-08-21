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
    "Abaddon": ["abaddon", "aba"],
    "Alchemist": ["alchemist", "alc", "alch"],
    "Ancient Apparition": ["ancientapparition", "aa"],
    "Anti-Mage": ["antimage", "am"],
    "Arc Warden": ["arcwarden", "arc", "aw"],
    "Axe": ["axe"],
    "Bane": ["bane"],
    "Batrider": ["batrider", "bat"],
    "Beastmaster": ["beastmaster", "bm"],
    "Bloodseeker": ["bloodseeker", "bs"],
    "Bounty Hunter": ["bountyhunter", "bh"],
    "Brewmaster": ["brewmaster", "brew"],
    "Bristleback": ["bristleback", "bb"],
    "Broodmother": ["broodmother", "brood"],
    "Centaur Warrunner": ["centaurwarrunner", "centaur", "cent"],
    "Chaos Knight": ["chaosknight", "ck"],
    "Chen": ["chen"],
    "Clinkz": ["clinkz"],
    "Clockwerk": ["clockwerk", "clock"],
    "Crystal Maiden": ["crystalmaiden", "cm"],
    "Dark Seer": ["darkseer", "ds"],
    "Dark Willow": ["darkwillow", "dw"],
    "Dawnbreaker": ["dawnbreaker", "db"],
    "Dazzle": ["dazzle"],
    "Death Prophet": ["deathprophet", "dp"],
    "Disruptor": ["disruptor"],
    "Doom": ["doom"],
    "Dragon Knight": ["dragonknight", "dk"],
    "Drow Ranger": ["drowranger", "drow"],
    "Earth Spirit": ["earthspirit", "es"],
    "Earthshaker": ["earthshaker", "shaker", "earth"],
    "Elder Titan": ["eldertitan", "et", "elder"],
    "Ember Spirit": ["emberspirit", "ember"],
    "Enchantress": ["enchantress", "ench"],
    "Enigma": ["enigma"],
    "Faceless Void": ["facelessvoid", "fv"],
    "Grimstroke": ["grimstroke", "grim"],
    "Gyrocopter": ["gyrocopter", "gyro"],
    "Hoodwink": ["hoodwink", "hood"],
    "Huskar": ["huskar"],
    "Invoker": ["invoker", "inv"],
    "Io": ["io", "wisp"],
    "Jakiro": ["jakiro"],
    "Juggernaut": ["juggernaut", "jugg"],
    "Kezi": ["kez"],
    "Keeper of the Light": ["keeperofthelight", "kotl"],
    "Kunkka": ["kunkka"],
    "Legion Commander": ["legioncommander", "lc"],
    "Leshrac": ["leshrac", "lesh"],
    "Lich": ["lich"],
    "Lifestealer": ["lifestealer", "ls", "naix"],
    "Lina": ["lina"],
    "Lion": ["lion"],
    "Lone Druid": ["lonedruid", "ld"],
    "Luna": ["luna"],
    "Lycan": ["lycan"],
    "Magnus": ["magnus"],
    "Marci": ["marci"],
    "Mars": ["mars"],
    "Medusa": ["medusa"],
    "Meepo": ["meepo"],
    "Mirana": ["mirana"],
    "Monkey King": ["monkeyking", "mk"],
    "Morphling": ["morphling", "morph"],
    "Muerta": ["muerta"],
    "Naga Siren": ["nagasiren", "naga"],
    "Nature's Prophet": ["naturesprophet", "np", "furion"],
    "Necrophos": ["necrophos", "necro", "necr"],
    "Night Stalker": ["nightstalker", "ns"],
    "Nyx Assassin": ["nyxassassin", "nyx"],
    "Ogre Magi": ["ogremagi", "ogre"],
    "Omniknight": ["omniknight", "omni"],
    "Oracle": ["oracle"],
    "Outworld Destroyer": ["outworlddestroyer", "od"],
    "Pangolier": ["pangolier", "pango"],
    "Phantom Assassin": ["phantomassassin", "pa"],
    "Phantom Lancer": ["phantomlancer", "pl"],
    "Phoenix": ["phoenix"],
    "Primal Beast": ["primalbeast", "pb"],
    "Puck": ["puck"],
    "Pudge": ["pudge"],
    "Pugna": ["pugna"],
    "Queen of Pain": ["queenofpain", "qop"],
    "Razor": ["razor"],
    "Riki": ["riki"],
    "Ringmaster": ["ringmaster", "ring"],
    "Rubick": ["rubick"],
    "Sand King": ["sandking", "sk"],
    "Shadow Demon": ["shadowdemon", "sd", "shd"],
    "Shadow Fiend": ["shadowfiend", "sf"],
    "Shadow Shaman": ["shadowshaman", "shaman"],
    "Silencer": ["silencer"],
    "Skywrath Mage": ["skywrathmage", "sky"],
    "Slardar": ["slardar"],
    "Slark": ["slark"],
    "Snapfire": ["snapfire", "snap"],
    "Sniper": ["sniper"],
    "Spectre": ["spectre"],
    "Spirit Breaker": ["spiritbreaker", "sb", "bara"],
    "Storm Spirit": ["stormspirit", "storm"],
    "Sven": ["sven"],
    "Techies": ["techies"],
    "Templar Assassin": ["templarassassin", "ta"],
    "Terrorblade": ["terrorblade", "tb"],
    "Tidehunter": ["tidehunter", "tide", "th"],
    "Timbersaw": ["timbersaw", "timber"],
    "Tinker": ["tinker"],
    "Tiny": ["tiny"],
    "Treant Protector": ["treantprotector", "treant"],
    "Troll Warlord": ["trollwarlord", "troll"],
    "Tusk": ["tusk"],
    "Underlord": ["underlord", "pitlord"],
    "Undying": ["undying"],
    "Ursa": ["ursa"],
    "Vengeful Spirit": ["vengefulspirit", "venge"],
    "Venomancer": ["venomancer", "veno"],
    "Viper": ["viper"],
    "Visage": ["visage"],
    "Void Spirit": ["voidspirit", "vs", "void"],
    "Warlock": ["warlock"],
    "Weaver": ["weaver"],
    "Windranger": ["windranger", "wr"],
    "Winter Wyvern": ["winterwyvern", "ww"],
    "Witch Doctor": ["witchdoctor", "wd"],
    "Wraith King": ["wraithking", "wk"],
    "Zeus": ["zeus"],
}

# алиасы для поиска
HERO_ALIASES = {}
for hero_name, aliases in HEROES.items():
    for alias in aliases:
        HERO_ALIASES[alias.lower()] = hero_name 


# позиции для вывода
POSITIONS = {
    1: "Легкая линия",
    2: "Центральная линия",
    3: "Сложная линия",
    4: "Поддержка 1",
    5: "Поддержка 2",
}

# смайлики для позиций
line_emojis = {
        1: "🌞",
        2: "🧠",
        3: "💪",
        4: "🤝",
        5: "🤲",
    }
