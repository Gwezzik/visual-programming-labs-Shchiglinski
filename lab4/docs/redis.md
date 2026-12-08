# Redis: запуск, credentials и проверка

## Архитектура

В `docker-compose.yml` запускаются два контейнера в одной Docker-сети:
- `n8n` — редактор и исполнитель workflows, порт `5678`;
- `redis` — хранилище ключей, внутренний адрес контейнера `redis:6379`.

Постоянные тома:
- `./n8n-data:/home/node/.n8n` — база SQLite, encryption key, настройки и данные n8n;
- `./data:/data` — отдельная папка для файловых workflow;
- `redis-data:/data` — AOF persistence Redis.

## Запуск

```powershell
cd lab4
Copy-Item .env.example .env
docker compose up -d
docker compose ps
docker compose logs n8n
docker compose logs redis
```

Проверить Redis:

```powershell
docker compose exec redis redis-cli PING
```

Ожидаемый ответ: `PONG`.

## Redis credentials в n8n

Создать credential типа Redis:
- Host: `redis`
- Port: `6379`
- Database Number: `0`
- Password: оставить пустым (локальный учебный контейнер без пароля)
- SSL: выключено

Если Redis запущен отдельно на хосте командой `docker run -d --name redis -p 6379:6379 redis:7`, а n8n работает в другом Docker-контейнере, для Docker Desktop обычно используется Host `host.docker.internal`. В данной Compose-конфигурации правильный Host — `redis`.

## Flow 09 — SET и GET

1. Открыть `flow-09-redis.json`.
2. Выбрать Redis credentials в обоих Redis nodes.
3. Выполнить workflow.
4. Redis Set создаёт ключ `shchiglinski` со строковым значением.
5. Redis Get читает значение в поле `value`.
6. Проверить Output Redis Get.

## Flow 10 — DELETE и проверка

1. Открыть `flow-10-redis.json`.
2. Выбрать Redis credentials в Redis Delete и Redis Keys.
3. Выполнить workflow.
4. Redis Delete удаляет ключ `shchiglinski`.
5. Redis Keys проверяет точный шаблон ключа.
6. Code вычисляет `exists` и `status`.
7. IF направляет поток в TRUE, если ключ отсутствует.

## Почему вместо Redis Exists используется Redis Keys

В актуальном встроенном Redis node n8n перечислены операции Delete, Get, Increment, Info, Keys, List Length, Pop, Publish, Push и Set. Отдельной операции `Exists` в текущем node нет. Поэтому в flow 10 использована проверка через `Keys` с точным шаблоном, затем IF. Для ключа `shchiglinski` это корректно и наглядно показывает отсутствие записи.

## Ограничения безопасности

Redis в учебном Compose опубликован только на loopback `127.0.0.1:6379`, без пароля. Не выставлять такой Redis в публичный интернет. Для production нужны пароль/ACL, TLS, firewall и отдельная сеть.
