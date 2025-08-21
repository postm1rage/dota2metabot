from pathlib import Path
from dotenv import load_dotenv
import os

# загружаем .env
env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

# тг токен
TG_TOKEN = os.getenv("TG_TOKEN")

# редис
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
REDIS_DB = int(os.getenv("REDIS_DB", 0))
REDIS_TTL = int(os.getenv("CACHE_TTL", 3600))  # время хранения кэша в секундах

# стратз
STRATZ_API_URL = os.getenv("OPENDOTA_API_URL", "https://stratz.com/api") # хз нахуя
STRATZ_API_KEY = os.getenv("STRATZ_API_KEY")

# Настройки бота
COMMAND_PREFIX = "."  # префикс