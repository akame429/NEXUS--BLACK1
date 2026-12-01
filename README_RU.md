# NEXUS//BLACK — Telegram Mini App

Проект использует **Python + Flask + pyTelegramBotAPI (telebot)**. Aiogram не используется.

## Что внутри
- Telegram-бот: команда `/start` отправляет кнопку открытия Mini App.
- Веб-приложение с нижним меню: Главная, Задания, Профиль.
- Проверка подлинности `Telegram.WebApp.initData` на сервере.
- SQLite для сохранения Telegram-профиля.
- Flask слушает порт Render через `PORT`.

## Загрузка в GitHub с телефона
1. Распакуй ZIP на телефоне.
2. Открой репозиторий `NEXUS--BLACK1`.
3. Загрузи **все файлы и папку `web` изнутри папки NEXUS_BLACK1** в корень репозитория.
4. Убедись, что `main.py`, `config.py`, `database.py`, `security.py`, `requirements.txt` лежат прямо в корне, а не во вложенной папке.

## Настройка Render
Создай Python Web Service:
- Build Command: `pip install -r requirements.txt`
- Start Command: `python main.py`
- Root Directory: оставить пустым.

Environment Variables:
- `BOT_TOKEN` = токен бота из @BotFather
- `WEBAPP_URL` = `https://nexus-black1.onrender.com`

После загрузки файлов сделай Manual Deploy → Deploy latest commit.

## Важно
- Не записывай токен в файлы GitHub и никому его не отправляй.
- В Telegram открой чат с ботом и отправь `/start`.
- Бесплатный Render может усыплять сервис после периода бездействия. Поэтому мгновенный ответ после простоя не гарантируется.
- SQLite на бесплатном Render без Persistent Disk не гарантирует сохранность базы при пересоздании экземпляра. Сейчас база используется только для простого профиля.
