# Ачивка №1 — API Connector (CRUD)

## 1. Выбранный API

**DummyJSON — Recipes**  
Base URL: `https://dummyjson.com`  
Документация: https://dummyjson.com/docs/recipes  
Список из методички: https://github.com/public-apis/public-apis (раздел Test Data).

API предоставляет тестовые данные о рецептах и поддерживает GET, POST, PUT/PATCH и DELETE. Аутентификация для публичных рецептов не требуется.

**Ограничение:** DummyJSON — mock API. POST, PUT и DELETE имитируют изменения и возвращают результат операции, но не сохраняют изменения в постоянном серверном наборе данных. Постоянный CRUD приложения выполняется через Bubble DB; ачивка демонстрирует подключение и работу четырёх HTTP-методов.

## 2. Установка API Connector

1. Bubble Editor → Plugins → Add plugins.
2. Найти и установить официальный Bubble plugin `API Connector`.
3. Создать API `DummyJSON Recipes`.
4. Authentication: `None`.

API Connector позволяет использовать вызовы как Data source или Action. Каждый вызов необходимо Initialize до использования.

## 3. GET — получить список рецептов

- Call name: `GetRecipes`
- Use as: `Data`
- Method: `GET`
- URL: `https://dummyjson.com/recipes?limit=10`
- Headers: не нужны
- Body: пустой
- Нажать Initialize call.

Ожидаемая структура ответа:
```json
{
  "recipes": [
    {
      "id": 1,
      "name": "Classic Margherita Pizza",
      "ingredients": ["Pizza dough", "Tomato sauce"],
      "instructions": ["Preheat the oven", "Bake until ready"],
      "prepTimeMinutes": 20,
      "cookTimeMinutes": 15,
      "servings": 4,
      "difficulty": "Easy",
      "cuisine": "Italian",
      "image": "https://cdn.dummyjson.com/recipe-images/1.webp"
    }
  ],
  "total": 100,
  "skip": 0,
  "limit": 10
}
```

На странице `api-demo` создать Repeating Group, источник данных — `GetRecipes's recipes`; в ячейке показать `name`, `cuisine`, `difficulty`, `image`.

## 4. POST — создать рецепт

- Call name: `CreateRecipe`
- Use as: `Action`
- Method: `POST`
- URL: `https://dummyjson.com/recipes/add`
- Header: `Content-Type` = `application/json`
- Body type: JSON
- Body:
```json
{
  "name": "<name>"
}
```
- Параметр `name`: sample value `Test Recipe`; сделать доступным для workflow.
- Initialize call.

Пример ответа:
```json
{
  "id": 51,
  "name": "Test Recipe"
}
```

Workflow кнопки `API: Create`: вызвать `CreateRecipe`, передать `name = Input API Recipe Name's value`, показать возвращённые `name` и `id`.

## 5. PUT — изменить рецепт

- Call name: `UpdateRecipe`
- Use as: `Action`
- Method: `PUT`
- URL: `https://dummyjson.com/recipes/[id]`
- URL parameter `id`: sample value `1`; сделать параметр динамическим (снять Private, если Bubble скрывает его от workflow inputs).
- Header: `Content-Type` = `application/json`
- Body type: JSON
- Body:
```json
{
  "name": "<name>"
}
```
- Параметр `name`: sample value `Updated Test Recipe`.
- Initialize call.

Workflow кнопки `API: Update`: передать `id = 1`, `name = Input API Updated Name's value`, показать возвращённые `id` и `name`.

## 6. DELETE — удалить рецепт

- Call name: `DeleteRecipe`
- Use as: `Action`
- Method: `DELETE`
- URL: `https://dummyjson.com/recipes/[id]`
- URL parameter `id`: sample value `1`; сделать доступным для workflow.
- Body: пустой.
- Initialize call.

Ожидаемый ответ содержит объект, `isDeleted: true` и `deletedOn`.

Workflow кнопки `API: Delete`: вызвать `DeleteRecipe`, передать `id = 1`, показать результат и флаг `isDeleted`.

## 7. Проверка через curl

GET:
```bash
curl -i "https://dummyjson.com/recipes?limit=10"
```

POST:
```bash
curl -i -X POST "https://dummyjson.com/recipes/add" \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Recipe"}'
```

PUT:
```bash
curl -i -X PUT "https://dummyjson.com/recipes/1" \
  -H "Content-Type: application/json" \
  -d '{"name":"Updated Test Recipe"}'
```

DELETE:
```bash
curl -i -X DELETE "https://dummyjson.com/recipes/1"
```

## 8. Что объяснить на защите

- API Connector — встроенный плагин Bubble для подключения к внешним REST/JSON API.
- GET получает список данных и используется как Data source.
- POST отправляет тело запроса и демонстрирует создание.
- PUT передаёт id и новые значения для изменения.
- DELETE передаёт id ресурса для удаления.
- Initialize выполняет пробный запрос и анализирует структуру JSON.
- DummyJSON имитирует POST/PUT/DELETE и не меняет постоянный серверный набор данных. Постоянные записи Recipe хранятся в Bubble DB.

## 9. Безопасность

- Для публичного DummyJSON API key не нужен.
- Не помещать секреты или токены в публичные параметры.
- При использовании API с ключом помечать секретные headers/parameters как Private.
- Initialize выполняет HTTP-запрос, поэтому сначала проверять метод и тестовые значения.
