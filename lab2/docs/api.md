# API — лабораторная работа №2

Базовый адрес после запуска Node-RED: `http://localhost:1880`.

## 1. GET /api/text

Возвращает простой текст.

Запрос:
```bash
curl.exe -i http://localhost:1880/api/text
```

Ответ: `200 OK`, Content-Type `text/plain; charset=utf-8`, body:
`Node-RED API is working — ЛР2, Щиглинский Яков.`

## 2. GET /api/info

Возвращает JSON с двумя полями.

Запрос:
```bash
curl.exe -i http://localhost:1880/api/info
```

Ответ `200 OK`:
```json
{
  "student": "Щиглинский Яков",
  "course": "Технологии визуального программирования"
}
```

## 3. GET /api/items/:id

Используется path parameter `id`.

### Успех — 200
```bash
curl.exe -i http://localhost:1880/api/items/1
```
```json
{
  "id": 1,
  "name": "Temperature sensor",
  "category": "IoT"
}
```
Также доступен `/api/items/2` — датчик влажности.

### Ошибка 400 — некорректный id
```bash
curl.exe -i http://localhost:1880/api/items/abc
```
```json
{
  "error": "Invalid id. Use a positive integer.",
  "received": "abc"
}
```
Ноль, отрицательное или нецелое значение также возвращает 400.

### Ошибка 404 — объект отсутствует
```bash
curl.exe -i http://localhost:1880/api/items/999
```
```json
{
  "error": "Item not found.",
  "requestedId": 999
}
```

## Реализация

Каждый endpoint использует отдельную пару `HTTP In` + `HTTP Response`. В третьем endpoint Function node читает `msg.req.params.id`, проверяет формат и наличие элемента, устанавливает `msg.statusCode`, `msg.headers` и `msg.payload`.
