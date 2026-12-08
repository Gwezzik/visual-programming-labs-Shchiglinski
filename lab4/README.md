# Лабораторная работа №4 — n8n

**Студент:** Щиглинский Яков  
**Группа:** УИР-241  
**Git email:** `jack.schiglinski@gmail.com`  
**Тема:** low-code автоматизация в n8n  
**Дополнительная ачивка:** №5.2 — REST API заметок с Redis в качестве хранилища.

## Состав

- `docker-compose.yml` — n8n + Redis, два постоянных тома для n8n (`/home/node/.n8n`, `/data`) и том для Redis.
- `.env.example` — версия и часовой пояс; скопировать в `.env`.
- `flows/` — 6 основных workflows, 2 Redis workflows и 5 endpoints REST API заметок.
- `docs/report.md` — отчёт.
- `docs/redis.md` — запуск Redis, credentials и проверка ключа.
- `docs/workflows.md` — импорт, описание нод и порядок запуска.
- `docs/achievement-5.2-redis-notes-api.md` — описание REST API заметок.
- `screenshots/README.md` — список реальных скриншотов.
- `tests/validate_workflows.py` — статическая проверка JSON и графов.
- `defense/` — пошаговая инструкция к защите.

## Быстрый запуск (Windows PowerShell / Terminal)

```powershell
cd lab4
Copy-Item .env.example .env
docker compose up -d
docker compose ps
```

Открыть <http://localhost:5678>, создать owner account, затем создать Redis credentials:
- Host: `redis`
- Port: `6379`
- Database: `0`
- Password: пустой
- SSL: выключен

Импортировать JSON-файлы из `flows/` по одному через меню Workflows → Import from File. Во всех Redis nodes выбрать созданные credentials.

## Важно

Docker в среде подготовки проекта недоступен, поэтому контейнеры не запускались, а workflows не импортировались и не выполнялись в реальном n8n. JSON-файлы проверяются статически; фактические скриншоты, запуск, проверка HTTP и Redis выполняются на компьютере студента.
