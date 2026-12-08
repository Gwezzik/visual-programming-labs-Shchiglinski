# Отчёт по лабораторной работе №2

**Дисциплина:** Технологии визуального программирования  
**Тема:** Node-RED — low-code платформа для разработки потоков обработки сообщений  
**Студент:** Щиглинский Яков  
**Git email:** jack.schiglinski@gmail.com  
**Группа:** GROUP_CODE — заменить на фактический код группы.

## 1. Цель работы

Освоить Node-RED как low-code инструмент: создать, импортировать и развернуть потоки, изучить базовые и расширенные ноды, обработать HTTP-запросы, MQTT-сообщения, данные Dashboard, Telegram, файлы и контекст.

## 2. Способ установки и версии

- Способ установки: Docker Desktop + официальный образ `nodered/node-red`.
- Порт редактора: `1880`.
- Локальная папка `lab2/node-red-data` монтируется в контейнер как `/data`.
- Node-RED version: **заполнить после запуска** (`docker exec -it node-red-lab2 node-red -v`).
- Node.js version в контейнере: **заполнить после запуска** (`docker exec -it node-red-lab2 node -v`).

## 3. Подготовленные потоки

Подготовлены к импорту отдельные JSON-файлы: Inject → Debug; Function; Switch; Change / Set; Template / Mustache; HTTP Request; MQTT; три GET API endpoints; Dashboard Gauge + Chart; Telegram bot; File read/write; Flow context.

Описание каждого потока находится в `flow-catalog.md`.

## 4. Дополнительная ачивка

Выбрана ачивка №16 — Subflow для чтения и записи файлов. Один reusable subflow используется в двух независимых потоках; `msg.filename` и `msg.operation` передаются динамически. Подробное описание — `achievement.md`.

## 5. Использованные AI-промпты

Примеры ключевых запросов:
- «Создай Function node для Node-RED, использующий const/let, if/else, цикл for, массив и объект; результат верни в msg.payload».
- «Подготовь Switch node, который направляет сообщения по значению msg.payload.average на два Debug-выхода».
- «Создай три GET endpoint в Node-RED: простой текст, JSON и endpoint с path parameter, который возвращает 400 и 404 при некорректных значениях».
- «Сформируй Mustache-шаблон, который превращает входной объект в JSON».
- «Создай flow MQTT publisher/subscriber с уникальным topic для студента».
- «Сделай переиспользуемый subflow для File In/File Out, который получает путь через msg.filename».

## 6. Освоенные ноды и механизмы

Inject, Debug, Function, Switch, Change, Template, HTTP Request, MQTT In/Out, HTTP In/Response, UI Gauge, UI Chart, Telegram Receiver/Sender, File In/Out, Catch, Flow Context и Subflow.

## 7. Проверка и скриншоты

Реальные скриншоты необходимо добавить после запуска и Deploy в Node-RED. Файлы должны находиться в `screenshots/`:
- `00-runtime-version.png`
- `01-inject-debug.png` … `12-context.png`
- `13-achievement-subflow.png`
- `api-text.png`, `api-info.png`, `api-items-ok.png`, `api-items-400.png`, `api-items-404.png`
- `dashboard.png`
- `telegram-chat.png`

Не вставлять макеты вместо снимков фактически работающего редактора и браузера.

## 8. Выводы

**Заполнить самостоятельно после выполнения и проверки потоков.** В 3–5 предложениях опиши, какие ноды освоены, как связаны сообщения, что показали HTTP и MQTT, и чем полезны контекст и subflow.
