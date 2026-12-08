# Отчёт по лабораторной работе №4

**Дисциплина:** Технологии визуального программирования  
**Тема:** n8n — low-code платформа автоматизации  
**Студент:** Щиглинский Яков  
**Группа:** УИР-241  
**Git email:** `jack.schiglinski@gmail.com`  
**Дополнительная ачивка:** №5.2 — REST API заметок с Redis в качестве хранилища.

## 1. Цель работы

Освоить n8n как low-code платформу автоматизации, запустить её в Docker, изучить основные nodes, подключить Redis, создать и удалить ключ, а также реализовать дополнительную интеграцию.

## 2. Установка и запуск

Подготовлен `docker-compose.yml` с сервисами n8n и Redis. n8n публикует порт `5678`, сохраняет состояние в `./n8n-data:/home/node/.n8n` и имеет второй volume `./data:/data`. Redis использует постоянный том `redis-data`.

Запуск:
```powershell
cd lab4
Copy-Item .env.example .env
docker compose up -d
```

Адрес редактора: `http://localhost:5678`.

**Фактический статус:** конфигурация и инструкции подготовлены. Docker в среде подготовки недоступен, поэтому запуск контейнеров, регистрация в n8n и скриншоты запуска должны быть выполнены на компьютере студента. Не отмечать запуск как проверенный до фактического `docker compose ps` и открытия редактора.

## 3. Основные workflows

Подготовлены отдельные JSON exports:
1. `flow-01-manual-set.json` — Manual Trigger → Set → Code; задаёт payload и topic с фамилией.
2. `flow-02-code.json` — Manual Trigger → Code → NoOp; демонстрирует let/const, if/else, цикл for, массив, объект и payload.
3. `flow-03-if.json` — Manual Trigger → Code → IF → две NoOp ветки; проверяет payload.
4. `flow-04-set.json` — Manual Trigger → Set → Code; задаёт topic, timestamp, payload и показывает полный объект сообщения.
5. `flow-05-http.json` — Manual Trigger → HTTP Request → Code; GET к публичному Chuck Norris API с JSON-ответом.
6. `flow-06-schedule.json` — Schedule Trigger → Code; запускает возврат текущего времени каждые пять минут.
7. `flow-09-redis.json` — Manual Trigger → Redis Set → Redis Get.
8. `flow-10-redis.json` — Manual Trigger → Redis Delete → Redis Keys → Code → IF; проверяет отсутствие ключа.

## 4. Redis

В Compose Redis доступен для n8n по адресу `redis:6379`. Redis credentials: Host `redis`, Port `6379`, Database `0`, пустой пароль, SSL выключен.

Ключ для базовой демонстрации: `shchiglinski`.

**Замечание по методичке:** в текущем встроенном Redis node n8n нет отдельной операции Exists. Для проверки отсутствия ключа использована операция Keys с точным шаблоном и последующий IF. Это отражено в `docs/redis.md`.

## 5. Дополнительная ачивка №5.2

Реализуется REST API заметок с Redis в качестве хранилища. Заметки хранятся по ключу `notes:shchiglinski:<id>` в виде JSON-строки.

Подготовлены endpoints:
- GET `/api/notes`;
- POST `/api/notes`;
- GET `/api/notes/:id`;
- PUT `/api/notes/:id`;
- DELETE `/api/notes/:id`.

Каждый endpoint хранится в отдельном workflow JSON. Для проверки используются curl-примеры в `docs/achievement-5.2-redis-notes-api.md`.

**Фактический статус:** workflow exports подготовлены и прошли статическую проверку JSON/графов. Для подтверждения ачивки нужно импортировать их в запущенный n8n, назначить Redis credentials, опубликовать и выполнить реальные HTTP-запросы. Скриншоты добавить после проверки.

## 6. AI-промпты

Подготовленные промпты и инструкции:
- запрос для генерации базового workflow Manual Trigger → Set → Code;
- запрос для демонстрации JavaScript-конструкций в Code node;
- запрос для проверки IF-ветвления;
- запрос для Set с timestamp и полным message object;
- запрос для HTTP Request к публичному JSON API;
- запрос для Schedule Trigger;
- запрос для Redis SET/GET/DELETE;
- запрос для REST API заметок с Redis.

Ключевые примеры собраны в `docs/prompts.md`.

## 7. Освоенные nodes

Manual Trigger, Set (Edit Fields), Code, NoOp, IF, HTTP Request, Schedule Trigger, Redis, Webhook, Respond to Webhook.

## 8. Скриншоты

Перечень обязательных снимков находится в `screenshots/README.md`. Скриншоты должны быть сняты из реального Docker Desktop, n8n Editor, Executions и HTTP-клиента. Макеты не заменяют фактические доказательства.

## 9. Выводы

**Заполнить после запуска:** опиши своими словами, как n8n связывает nodes в workflow, как передаются JSON items, чем отличаются Manual Trigger и Schedule Trigger, как HTTP Request получает внешний JSON, как Redis хранит ключи и как Webhook предоставляет REST endpoint для заметок.

## 10. История Git

Методичка требует не менее шести осмысленных коммитов. История создаётся отдельными коммитами по конфигурации, основным workflows, Redis, дополнительной ачивке, документации и инструкции защиты. Снимок `git log --oneline` добавить в `screenshots/`.
