# Дополнительная ачивка №5.2 — REST API заметок с Redis

## Что реализовано в JSON workflows

Хранилище — Redis. Каждая заметка сериализуется в JSON и записывается отдельным ключом:

`notes:shchiglinski:<id>`

REST endpoints:

| Метод | Путь | Назначение | Успех |
|---|---|---|---|
| GET | `/api/notes` | получить все заметки | 200 |
| POST | `/api/notes` | создать заметку | 201 |
| GET | `/api/notes/:id` | получить одну заметку | 200 / 404 |
| PUT | `/api/notes/:id` | изменить заметку | 200 / 404 |
| DELETE | `/api/notes/:id` | удалить заметку | 200 / 404 |

## Формат заметки

```json
{
  "id": "unique-id",
  "title": "Название",
  "content": "Текст заметки",
  "createdAt": "ISO-8601",
  "updatedAt": "ISO-8601"
}
```

## Файлы

- `flow-11-notes-get-all.json`
- `flow-12-notes-create.json`
- `flow-13-notes-get-one.json`
- `flow-14-notes-update.json`
- `flow-15-notes-delete.json`

## Проверка API

После импорта всех пяти workflows:
1. Назначить Redis credentials каждому Redis node.
2. Сохранить и опубликовать все workflows.
3. Использовать production webhook URLs, которые n8n показывает в Webhook node.
4. Примеры запросов ниже предполагают локальный адрес `http://localhost:5678/webhook`.

### Создать заметку

```bash
curl -X POST http://localhost:5678/webhook/api/notes \
  -H "Content-Type: application/json" \
  -d '{"title":"Проверка n8n","content":"Первая заметка через REST API"}'
```

### Получить все заметки

```bash
curl http://localhost:5678/webhook/api/notes
```

### Получить одну заметку

Подставить `id` из ответа POST:

```bash
curl http://localhost:5678/webhook/api/notes/<id>
```

### Изменить заметку

```bash
curl -X PUT http://localhost:5678/webhook/api/notes/<id> \
  -H "Content-Type: application/json" \
  -d '{"title":"Обновлённое название","content":"Текст изменён"}'
```

### Удалить заметку

```bash
curl -X DELETE http://localhost:5678/webhook/api/notes/<id>
```

## Важные детали

- Webhook должен быть настроен на Respond to Webhook.
- Production URL работает после публикации workflow. Test URL работает только во время ожидания тестового события.
- GET all использует Redis Keys по префиксу `notes:shchiglinski:*`. Для небольшого учебного набора это подходит; для большого production-хранилища предпочтительнее SCAN/индекс.
- Вебхуки в учебной конфигурации не защищены аутентификацией. Не открывать их в интернет без Header Auth/JWT и HTTPS.
- В реальном n8n импортированные workflow требуют вручную выбрать Redis credential.
