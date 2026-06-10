
## Функционал
- Анализ длины строки, реверс текста, проверка на палиндром.
- Healthcheck эндпоинт (`/health`) для оркестраторов (Docker/Kubernetes).
- Структурированное логирование с настраиваемым уровнем (`LOG_LEVEL`).
- Автоматическая генерация Swagger/OpenAPI документации.

## Технологический стек
- **Language:** Python 3.11
- **Framework:** FastAPI + Uvicorn
- **Testing:** Pytest + HTTPX
- **Containerization:** Docker, Docker Compose
- **Security:** Non-root user execution (`appuser`, UID 1000)

## Запуск

1. Клонируйте репозиторий.
2. Создайте файл конфигурации из шаблона:
   ```cmd
   copy .env.example .env