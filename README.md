# Dota 2 Meta Bot

Телеграм-бот для получения актуальной статистики героев из Dota 2 на основе **GraphQL-запросов** к [Stratz API](https://api.stratz.com/graphiql).  
Данные кэшируются в Redis и обновляются автоматически каждый час.

## 🚀 Возможности
- Команда `/meta` — отображение топа героев по винрейту в текущей мете.
- Команда `/hero <имя>` — детальная статистика по конкретному герою:
  - общий винрейт;
  - основная позиция;
  - винрейт по каждой из 5 ролей;
  - количество матчей.
- Дополнительные команды: `/start`, `/help`, `/about`, `йоу`.

## 🛠 Используемый стек
- [Python 3.10+](https://www.python.org/)
- [aiogram](https://github.com/aiogram/aiogram) — Telegram Bot API
- [Redis](https://redis.io/) — кэширование данных
- [GraphQL](https://graphql.org/) — запросы к [Stratz API](https://api.stratz.com/graphiql)
- [pytest](https://pytest.org/) — тестирование
- [python-dotenv](https://pypi.org/project/python-dotenv/) — работа с переменными окружения

## 📂 Структура проекта
dota2metabot/
├── handlers/ # обработчики команд бота
│ ├── about.py
│ ├── help.py
│ ├── hero.py
│ ├── meta.py
│ ├── start.py
│ └── yo.py
├── services/ # работа с внешними сервисами
│ └── stratz.py # GraphQL-запросы к Stratz API
├── tests/ # тесты
│ └── test_stratz.py
├── utils/ # вспомогательные утилиты
├── config.py # конфигурация проекта
├── main.py # точка входа
├── parse.py # вспомогательный парсер
├── requirements.txt # зависимости
└── .env # переменные окружения


## ⚙️ Установка и запуск

1. Клонировать репозиторий:
   ```bash
   git clone https://github.com/username/dota2metabot.git
   cd dota2metabot
````

2. Установить зависимости:

   ```bash
   pip install -r requirements.txt
   ```

3. Создать файл `.env` и указать в нём ключи:

   ```env
   TG_TOKEN=your_telegram_bot_token
   STRATZ_API_KEY=your_stratz_api_key
   REDIS_HOST=localhost
   REDIS_PORT=6379
   REDIS_DB=0
   ```

4. Запустить Redis (если он не запущен локально):

   ```bash
   redis-server
   ```

5. Запустить бота:

   ```bash
   python main.py
   ```

## 🧪 Тестирование

Для запуска тестов используется `pytest`:

```bash
pytest
```

## 📌 Примечания

* Все данные о героях берутся из Stratz GraphQL API.
* Кэш обновляется при старте бота и далее автоматически раз в час.
* В случае недоступности Stratz API бот продолжает работать с последними сохранёнными данными.

```

Если хочешь, могу сразу подготовить версию с рабочими ссылками и примером `.env.example`, чтобы прям можно было клонировать и запускать без ручной подгонки. Сделать?
```
