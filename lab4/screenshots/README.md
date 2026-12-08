# Скриншоты ЛР4 — n8n

Все файлы ниже должны быть настоящими снимками экрана из Docker Desktop, n8n Editor/Executions и HTTP-клиента. Не заменяй их искусственно созданными изображениями.

## Часть 1 — установка
- `01-docker-compose.png` — Docker Desktop или терминал с `docker compose ps`, оба контейнера running.
- `02-n8n-owner.png` — открытый `http://localhost:5678` и созданная учётная запись (не показывать пароль).

## Часть 2 — nodes
- `03-flow-01.png` — Manual Trigger → Set → Code и output.
- `04-flow-02.png` — Code node с JS-конструкциями и output payload.
- `05-flow-03.png` — IF с true/false ветками.
- `06-flow-04.png` — Set с topic/timestamp/payload и полный объект в Code.
- `07-flow-05.png` — HTTP Request GET и JSON response.
- `08-flow-06.png` — Schedule Trigger с интервалом 5 минут и execution.

## Часть 3 — Redis
- `09-redis-credentials.png` — Redis credentials (пароль не показывать).
- `10-redis-set-get.png` — запись и чтение `shchiglinski`.
- `11-redis-delete.png` — удаление ключа.
- `12-redis-absence-check.png` — Keys/IF показывает ABSENT.

## Часть 4 — ачивка №5.2
- `13-notes-api-get-all.png` — GET /api/notes.
- `14-notes-api-post.png` — POST и созданная заметка с id.
- `15-notes-api-get-one.png` — GET одной заметки.
- `16-notes-api-put.png` — PUT и изменённые данные.
- `17-notes-api-delete.png` — DELETE и подтверждение удаления.

## Часть 5 — Git и итог
- `18-git-history.png` — `git log --oneline` с не менее чем 6 коммитами Lab4.
- `19-n8n-overview.png` — общий список импортированных workflows.
