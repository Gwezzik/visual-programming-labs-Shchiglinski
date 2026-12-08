# Node-RED user directory

Папка монтируется Docker Compose в `/data` контейнера.

После первого запуска установи дополнительные ноды:

```bash
docker exec -it node-red-lab2 sh
cd /data
npm install
exit
docker restart node-red-lab2
```

Пакеты:
- `node-red-dashboard@3.6.6` — Gauge и Chart, требуются методичкой.
- `node-red-contrib-telegrambot@19.0.5` — Telegram receiver/sender.

Не добавляй Telegram token в Git. Введи его только в конфигурации `telegram bot` внутри редактора Node-RED.
