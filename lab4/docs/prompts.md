# AI-промпты — ЛР4 n8n

Промпты предназначены для помощи при настройке workflows в n8n. Экспорт JSON остаётся проверяемым результатом; перед защитой нужно импортировать и запустить каждый workflow.

## 1. Manual Trigger → Set → Code

```text
Создай workflow n8n Manual Trigger → Set → Code. В Set задай payload = «Щиглинский Яков», topic = «lab4/Shchiglinski/basic». В Code выведи полный входной JSON в console.log и верни тот же объект с debug и processedAt. Не используй внешние credentials.
```

## 2. Code node

```text
Создай workflow Manual Trigger → Code → NoOp. В Code используй const, let, массив, объект, цикл for и if/else. Верни один item с объектом payload, содержащим фамилию Shchiglinski, группу УИР-241, массив значений, рассчитанную сумму и статус проверки.
```

## 3. IF

```text
Создай workflow Manual Trigger → Code → IF → два NoOp. Code формирует строковый payload с фамилией Shchiglinski. IF проверяет, содержит ли payload эту фамилию. Подключи обе ветки: true и false.
```

## 4. Set fields

```text
Создай workflow Manual Trigger → Set → Code. Set должен задать topic, timestamp в ISO-формате и payload со студентом Щиглинский Яков, группа УИР-241. Code должен вывести полный объект сообщения в консоль и вернуть его в output.
```

## 5. HTTP Request

```text
Создай workflow Manual Trigger → HTTP Request → Code. Выполни GET к публичному API https://api.chucknorris.io/jokes/random без токена. Формат ответа JSON. В Code верни текст joke, categories, источник и время получения.
```

## 6. Schedule Trigger

```text
Создай workflow Schedule Trigger → Code. Настрой запуск каждые 5 минут. В Code верни текущий ISO timestamp, студента и группу. Укажи, что workflow нужно опубликовать для автоматического запуска.
```

## 7. Redis

```text
Создай два отдельных workflow. Первый: Manual Trigger → Redis Set → Redis Get, ключ shchiglinski и значение с именем студента и группой. Второй: Manual Trigger → Redis Delete → Redis Keys → Code → IF, чтобы удалить ключ и проверить, что список совпадений пуст.
```

## 8. Ачивка №5.2 — REST API заметок

```text
Спроектируй в n8n REST API для заметок с Redis как хранилищем. Нужны endpoints GET /api/notes, POST /api/notes, GET /api/notes/:id, PUT /api/notes/:id, DELETE /api/notes/:id. Храни каждую заметку в ключе notes:shchiglinski:<id> как JSON. Используй Webhook, Redis, Code и Respond to Webhook nodes. Верни корректные HTTP-коды 200, 201 и 404; проверь обязательное поле title при создании. Не требуй внешних API-ключей.
```
