# FastAPI: контейнеризация и автоматический деплой

Учебный проект для практической работы «Контейнеризация и автоматический деплой».

## Состав проекта

- **app** — FastAPI-приложение.
- **db** — PostgreSQL 16.
- **redis** — Redis 7, брокер сообщений.
- **celery_worker** — фоновый обработчик задач Celery.

Приложение и Celery Worker собираются из одного Dockerfile, но запускаются разными командами.

## Требования

- Docker Desktop с Docker Compose
- Git
- Python 3.12 (для локального запуска тестов, необязательно при запуске через Docker)

## Запуск

1. Склонируйте репозиторий или откройте папку проекта.
2. Убедитесь, что файл `.env.docker` находится рядом с `docker-compose.yml`.
3. В терминале из корневой папки выполните:

```bash
docker compose up --build
```

После запуска:

- API: http://localhost:8000
- Swagger: http://localhost:8000/docs
- Проверка приложения: http://localhost:8000/health
- Проверка PostgreSQL: http://localhost:8000/health/db
- Проверка Redis: http://localhost:8000/health/redis

Остановка контейнеров:

```bash
docker compose down
```

Остановка с удалением данных PostgreSQL:

```bash
docker compose down -v
```

**Внимание:** команда `docker compose down -v` удаляет том с данными базы данных.

## Почему внутри Docker используется имя сервиса

Внутри сети Docker Compose контейнеры обращаются друг к другу по именам сервисов. Поэтому в `.env.docker` указаны:

- PostgreSQL: `db:5432`
- Redis: `redis:6379`

`localhost` внутри контейнера указывает на сам этот контейнер, а не на соседний сервис.

При обычном локальном запуске приложения вне Docker адреса обычно будут другими, например `localhost`. Для данного Compose-окружения используются адреса сервисов.

## Проверка тестов

Локально:

```bash
python -m pip install -r requirements.txt
pytest -v
```

GitHub Actions запускает `pytest` при push в `main` и при создании pull request в `main`. Workflow находится в `.github/workflows/tests.yml`.

## Celery Worker

Worker запускается отдельным сервисом:

```bash
celery -A app.celery_app.celery worker --loglevel=info
```

Пример фоновой задачи `add` находится в `app/tasks.py`. Приложение и worker используют один и тот же образ, но разные команды запуска.

## Публикация на GitHub

Создайте пустой репозиторий на GitHub, затем из папки проекта выполните:

```bash
git init
git add .
git commit -m "Add Docker Compose FastAPI project"
git branch -M main
git remote add origin https://github.com/ВАШ_ЛОГИН/ВАШ_РЕПОЗИТОРИЙ.git
git push -u origin main
```

После push откройте вкладку **Actions** в GitHub и убедитесь, что workflow завершился успешно.

## Деплой на Railway

1. Создайте аккаунт на Railway и подключите GitHub.
2. Создайте новый проект и выберите деплой из GitHub-репозитория.
3. Для приложения настройте сборку через `Dockerfile`.
4. Добавьте PostgreSQL и Redis как отдельные сервисы Railway.
5. В переменных окружения приложения укажите адреса подключённых сервисов, используя выданные Railway значения подключения. Не используйте локальные адреса `db` и `redis`, если Railway не предоставляет такие имена в своей сети.
6. Убедитесь, что приложение слушает `0.0.0.0` и использует порт, назначенный платформой. При необходимости настройте запуск Uvicorn на переменную `PORT`.
7. Сгенерируйте публичный домен и проверьте `/docs`.

**Публичный URL после реального деплоя:** `ВСТАВИТЬ_ССЫЛКУ_ИЗ_RAILWAY`

Деплой нельзя считать выполненным, пока приложение действительно не опубликовано и `/docs` не открывается из интернета.

## Структура

```text
.
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── celery_app.py
│   └── tasks.py
├── tests/
│   └── test_main.py
├── .github/
│   └── workflows/
│       └── tests.yml
├── .dockerignore
├── .gitignore
├── .env.docker
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```
