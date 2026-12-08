# Каталог и логика потоков

## 01 — Inject → Debug
Inject отправляет фамилию в `msg.payload` и topic `lab2/shchiglinski/GROUP_CODE/basic` раз в 5 секунд. Debug настроен на полный объект сообщения.

## 02 — Function
Function использует `const`, `let`, массив, цикл `for`, `if/else` и объект. Результат содержит входное значение, массив, сумму, среднее и категорию.

## 03 — Switch
Function формирует `payload.average`. Switch направляет значения от 8 включительно в Debug 1, а значения ниже 8 — в Debug 2. Для проверки второго выхода измени Inject с 9 на 1.

## 04 — Change
Change задаёт `msg.topic`, вычисляет `msg.timestamp` через JSONata `$millis()` и перезаписывает `msg.payload`.

## 05 — Template
Inject отправляет объект с данными студента, группы и температуры. Template использует Mustache и формирует из объекта новый JSON.

## 06 — HTTP Request
HTTP Request выполняет GET к публичному API `https://catfacts.ninja/fact`, Return настроен на parsed JSON object.

## 07 — MQTT
Inject с интервалом 5 секунд запускает генератор случайной температуры. MQTT Out публикует JSON в публичный брокер HiveMQ. MQTT In подписан на тот же topic, Debug показывает полученное сообщение.

## 08 — GET endpoints
Три независимые HTTP In → Function → HTTP Response ветви. Третий endpoint принимает `:id` и возвращает 200, 400 или 404.

## 09 — Dashboard
Function имитирует температуру в диапазоне 18–28 °C. Одно сообщение направляется в Gauge и Chart. Dashboard открывается по `http://localhost:1880/ui`.

## 10 — Telegram
Receiver принимает входящее сообщение. Function распознаёт `/start` и `/status`, а остальные сообщения возвращает с префиксом `Echo:`. Sender отвечает в исходный чат.

## 11 — Files
Ветка записи создаёт JSONL и добавляет строку в `/data/lab2/storage/telemetry.jsonl`. Ветка чтения возвращает весь файл как UTF-8. Каталог `/data` сохраняется в локальном volume.

## 12 — Flow context
Одна Function увеличивает `flow.counter`, другая читает текущее значение. По умолчанию context хранится в памяти runtime.

## 13 — Achievement 16: Subflow
Один и тот же subflow принимает `msg.operation` (`write` или `read`) и `msg.filename`. Он используется в двух отдельных flow: один записывает файл, второй читает его. Путь передаётся через msg, а не зашит в нодах subflow.
