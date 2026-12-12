# Calorie Tracker

Бэкенд приложения: трекер привычек + оценка калорийности еды по фото.
Дипломный проект по специальности «Разработчик программного обеспечения».

> **Статус: в разработке.** Готовы авторизация и база данных. Трекер привычек и анализ еды по фото пока в виде схемы БД и экспериментов.

## Цель проекта

По фотографии блюда определить, что на тарелке, оценить размер порции и посчитать калории. Дополнительно приложение ведёт трекер привычек. Планируется мобильный клиент и публикация в Google Play.

## Что уже сделано

- Регистрация и вход: `POST /register`, `POST /login`. Пароли хэшируются через Argon2 (`pwdlib`), выдаётся JWT на 3 дня.
- Проверка занятости имени и email (ответ `409`), валидация пустых полей.
- Схема БД на SQLAlchemy: `users`, `habits`, `completion` (уникальная пара «привычка + дата»). Миграции через Alembic.
- Эндпоинты `GET /` и `GET /health`.
- Тест подключения к базе (pytest).
- Эксперименты с оценкой размера порции (папка `experiments/`):
  - `depth_test.py` и `create_map.py`: карта глубины моделью Depth Anything V2 Small;
  - `card_scale.py`: поиск банковской карты на фото через OpenCV и расчёт пикселей на сантиметр (размер карты 8,56 × 5,398 см служит эталоном масштаба).

## В планах

- [ ] CRUD привычек и отметки выполнения (код-набросок закомментирован в `main.py`)
- [ ] Распознавание продуктов на фото (YOLOX)
- [ ] Оценка объёма порции по карте глубины и расчёт калорий
- [ ] Мобильный клиент
- [ ] Docker и деплой
- [ ] Публикация в Google Play

## Стек

| Часть | Технологии |
|---|---|
| Бэкенд | Python 3.13, FastAPI |
| База данных | PostgreSQL, SQLAlchemy, Alembic |
| Авторизация | JWT (PyJWT), Argon2 (pwdlib) |
| Компьютерное зрение | PyTorch, Hugging Face Transformers (Depth Anything V2), OpenCV |
| Инструменты | uv, pytest |

## Запуск

Нужны Python 3.13, [uv](https://docs.astral.sh/uv/) и запущенный PostgreSQL.

```bash
git clone https://github.com/sanzhar-developer/calorie-tracker.git
cd calorie-tracker
uv sync
```

Создай файл `.env` в корне проекта:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/calorie_tracker
SECRET_KEY=длинная_случайная_строка
```

Примени миграции и запусти сервер:

```bash
uv run alembic upgrade head
uv run fastapi dev src/python_projects/main.py
```

Swagger-документация: http://localhost:8000/docs

Тесты:

```bash
uv run pytest
```

> В `pyproject.toml` PyTorch подключён с индекса CUDA 12.8 (`pytorch-cu128`). Для экспериментов с моделью глубины нужна видеокарта NVIDIA (скрипты используют `device=0`).

## Структура

```
calorie-tracker/
├── src/python_projects/   # FastAPI-приложение: main, auth, models, schemas, database
├── alembic/               # миграции БД
├── experiments/           # эксперименты с картой глубины и масштабом
├── tests/
├── LICENSES.md            # лицензии сторонних моделей и библиотек
└── pyproject.toml
```

Папки `data/` и `outputs/` для экспериментов в репозиторий не попадают (см. `.gitignore`).

## Лицензии сторонних компонентов

Список и условия использования моделей в [LICENSES.md](LICENSES.md). Для коммерческого использования выбрана Depth Anything V2 Small (Apache-2.0).

## Автор

Санжар, [sanzhar-developer](https://github.com/sanzhar-developer)
