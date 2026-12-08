# Лабораторные работы по технологиям визуального программирования

**Студент:** Щиглинский Яков  
**Git email:** jack.schiglinski@gmail.com  
**Репозиторий:** `visual-programming-labs-Shchiglinski`

## Лабораторная работа №1
**Тема:** Моделирование процесса заказа еды в ресторане с доставкой с использованием Git и визуальных нотаций.

Каталоги:
- `lab1/docs/` — описание процесса и Mermaid-диаграммы;
- `lab1/diagrams/` — BPMN и UML Activity, исходники и PNG;
- `lab1/evidence/` — демонстрация Git Diff;
- `lab1/defense/` — инструкция к защите;
- `lab1/report.md` — отчёт.

## Просмотр диаграмм
- BPMN: `lab1/diagrams/process.bpmn` открыть в https://demo.bpmn.io/
- UML Activity: `lab1/diagrams/activity.drawio` открыть в https://app.diagrams.net/
- Sequence и Flowchart: код из Markdown-файлов открыть в https://mermaid.live/

## Настройка Git
В этой копии репозитория автор коммитов настроен локально:
- `user.name`: `Щиглинский Яков`
- `user.email`: `jack.schiglinski@gmail.com`

Для настройки глобально на своём компьютере:
```bash
git config --global user.name "Щиглинский Яков"
git config --global user.email "jack.schiglinski@gmail.com"
```

## Публикация на GitHub
Создай публичный пустой репозиторий `visual-programming-labs-Shchiglinski` (без автоматического README/.gitignore). Затем из корня проекта выполни:
```bash
git remote add origin https://github.com/<ВАШ_GITHUB_LOGIN>/visual-programming-labs-Shchiglinski.git
git push -u origin main
```
Замени `<ВАШ_GITHUB_LOGIN>` на свой логин GitHub.


## Лабораторная работа №2 — Node-RED

Папка `lab2/` содержит 12 обязательных потоков Node-RED, дополнительную ачивку №16 (Subflow для работы с файлами), документацию API, отчёт, Docker Compose-конфигурацию, скрипт проверки JSON-потоков и отдельную инструкцию по защите.

Запуск:
```bash
cd lab2
docker compose up -d
```
Редактор: http://localhost:1880

Импортируй файлы из `lab2/flows/` по одному через Menu → Import. Дополнительные пакеты описаны в `lab2/node-red-data/package.json`.

## Лабораторная работа №3 — Bubble

Папка `lab3/` содержит спецификацию приложения RecipeBook, AI-промпты, модель данных, CRUD workflows, API Connector CRUD на DummyJSON, отчёт и отдельную инструкцию по защите. Скриншоты добавляются после фактической работы в Bubble Editor и Preview.

## Лабораторная работа №4 — n8n

Папка `lab4/` содержит Docker Compose для n8n + Redis, шесть основных workflows, Redis SET/GET/DELETE, дополнительную ачивку №5.2 (REST API заметок с Redis), отчёт и отдельную инструкцию по защите. Перед сдачей необходимо запустить контейнеры, импортировать JSON, назначить Redis credentials и добавить реальные скриншоты.

