# Workflows: импорт и проверка

## Импорт

1. Запусти `docker compose up -d` из `lab4/`.
2. Открой `http://localhost:5678` и создай owner account.
3. Создай Redis credentials один раз: Host `redis`, Port `6379`, Database `0`, password пустой, SSL off.
4. В n8n выбери Workflows → Import from File.
5. Импортируй каждый JSON из `lab4/flows/` отдельно.
6. В каждом Redis node выбери Redis credentials.
7. Сохрани workflow. Не публикуй расписание до проверки ручных потоков.

## Именование

Каждый workflow имеет в названии фамилию `Shchiglinski` и группу `УИР-241`; данные студента также присутствуют в payload основных демонстраций и в заметках API.

## Основные workflows

| Файл | Цепочка | Что проверяет |
|---|---|---|
| `flow-01-manual-set.json` | Manual Trigger → Set → Code | payload, topic, debug |
| `flow-02-code.json` | Manual Trigger → Code → NoOp | let/const, if/else, for, массив, объект, payload |
| `flow-03-if.json` | Manual Trigger → Code → IF → 2 NoOp | true/false ветви |
| `flow-04-set.json` | Manual Trigger → Set → Code | topic, timestamp, payload, полный msg object |
| `flow-05-http.json` | Manual Trigger → HTTP Request → Code | GET к публичному API, JSON |
| `flow-06-schedule.json` | Schedule Trigger → Code | время каждые 5 минут |
| `flow-09-redis.json` | Manual Trigger → Redis Set → Redis Get | запись и чтение ключа |
| `flow-10-redis.json` | Manual Trigger → Redis Delete → Redis Keys → Code → IF | удаление и проверка отсутствия |

## Проверка

- Запусти каждый Manual Trigger через Execute workflow.
- Открой output Code/Redis nodes и проверь JSON.
- Для HTTP Request проверь, что ответ содержит `joke`.
- Для Schedule Trigger сохрани и опубликуй workflow: scheduled workflows не запускаются, пока не опубликованы.
- Для Redis сначала выполни flow 09, затем проверь значение, потом flow 10.

## Экспорты

Каждый workflow хранится отдельным JSON-файлом. После изменения в UI экспортируй его обратно и замени исходный файл в `flows/`, чтобы Git содержал актуальный вариант.
