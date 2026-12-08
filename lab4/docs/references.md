# Официальные технические источники

Проверялись при подготовке конфигурации и workflow exports.

1. [n8n — Install with Docker](https://docs.n8n.io/hosting/installation/docker/) — образ `n8nio/n8n`, порт 5678, постоянный volume `/home/node/.n8n`, часовой пояс.
2. [n8n — Install using Docker Compose](https://docs.n8n.io/deploy/host-n8n/install-options/install-using-docker-compose/) — Compose и рекомендации по запуску self-hosted n8n.
3. [n8n — Code node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) — JavaScript, режимы запуска и формат данных.
4. [n8n — Schedule Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/) — интервалы расписания и обязательная публикация workflow.
5. [n8n — Redis node](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.redis/) — доступные операции Redis.
6. [n8n — Redis credentials](https://docs.n8n.io/integrations/builtin/credentials/redis/) — host, port, database, password, SSL.
7. [n8n — Webhook node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/) — HTTP methods, route parameters, test/production URLs, response modes.
8. [n8n — Respond to Webhook](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.respondtowebhook/) — JSON response и HTTP status codes.

## Примечание по версии

На момент подготовки документации n8n Docker installation docs указывали stable `3.5.4`; версия закреплена в `.env.example` для воспроизводимости. При последующей установке можно обновить `N8N_VERSION`, сверив актуальный stable release с официальной документацией.

## Примечание по Redis Exists

Официальная документация и текущий исходный код встроенного Redis node перечисляют Delete, Get, Increment, Info, Keys, List Length, Pop, Publish, Push и Set. Отдельной операции Exists нет. В `flow-10-redis.json` отсутствие ключа проверяется через точный `Keys` query и IF.
