# Архитектура ЛР4

## Локальный runtime

```mermaid
flowchart LR
    Browser[Browser] -->|http://localhost:5678| N8N[n8n Editor / Webhooks]
    N8N -->|Redis protocol :6379| Redis[(Redis 7)]
    N8N -->|/home/node/.n8n| State[(n8n persistent data)]
    N8N -->|/data| Files[(Shared files volume)]
    Redis --> RedisVol[(Redis AOF volume)]
```

## Базовые workflows

```mermaid
flowchart TD
    M[Manual Trigger] --> S[Set]
    S --> C[Code]
    M2[Manual Trigger] --> C2[Code] --> N[NoOp]
    M3[Manual Trigger] --> C3[Code] --> I{IF}
    I -->|true| T[NoOp TRUE]
    I -->|false| F[NoOp FALSE]
    M4[Manual Trigger] --> H[HTTP Request] --> C4[Code]
    SC[Schedule Trigger: 5 min] --> C5[Code]
```

## Ачивка №5.2 — REST API заметок

```mermaid
flowchart TD
    W[Webhook] --> V[Validate / Prepare]
    V --> D{Valid / Found?}
    D -->|yes| R[Redis GET / SET / DELETE]
    R --> P[Respond to Webhook]
    D -->|no| E[Error response]
    E --> P
```

Каждая REST-операция экспортирована в отдельный workflow. Для GET списка Redis Keys выбирает ключи по префиксу `notes:shchiglinski:*`.
