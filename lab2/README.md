# Лабораторная работа №2 — Node-RED

Студент: **Щиглинский Яков**  
Git email: `jack.schiglinski@gmail.com`  
Группа: `GROUP_CODE` — заменить на фактический код группы.

## Запуск

1. Установить Docker Desktop.
2. Открыть терминал в папке `lab2`.
3. Выполнить `docker compose up -d`.
4. Открыть http://localhost:1880.
5. Установить дополнительные ноды из `node-red-data/package.json`.
6. Импортировать JSON-файлы из `flows/` через Menu → Import. Импортируй каждый файл отдельно как новый flow.
7. Нажать Deploy и проверить Debug, браузерные endpoints, Dashboard и Telegram.

## Каталог потоков

| Файл | Назначение |
|---|---|
| `flow-01-inject-debug.json` | Inject → Debug, интервал 5 секунд |
| `flow-02-function.json` | JS: массив, цикл, условия и объект |
| `flow-03-switch.json` | Разветвление на два выхода |
| `flow-04-change.json` | Изменение topic, timestamp и payload |
| `flow-05-template.json` | Mustache → JSON |
| `flow-06-http-request.json` | GET к публичному API |
| `flow-07-mqtt.json` | Публикация и подписка MQTT |
| `flow-08-endpoints.json` | GET /api/text, /api/info, /api/items/:id |
| `flow-09-dashboard.json` | Gauge и Chart |
| `flow-10-telegram.json` | /start, /status и echo |
| `flow-11-files.json` | Чтение и запись JSONL |
| `flow-12-context.json` | Flow context counter |
| `flow-13-achievement-16-subflow-files.json` | Ачивка 16: reusable file subflow |

## Перед импортом

- В потоках используется `GROUP_CODE` как заполнитель: замени его на реальный код своей группы.
- MQTT topic персонализирован фамилией и группой.
- Telegram token не включён в JSON и не должен попадать в Git. После создания бота через @BotFather введи token в конфигурацию `telegram bot`.
- Dashboard и Telegram требуют установки дополнительных пакетов.
- Скриншоты Node-RED и фактические версии Node-RED/Node.js необходимо снять после локального запуска. Они не подменены макетами.

## Проверка

```bash
node lab2/tests/validate-flows.js
git status
git log --oneline
```
