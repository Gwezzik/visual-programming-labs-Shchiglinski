# CRUD Workflows — RecipeBook

Страница: `my-recipes`. Data Type: `Recipe`.

Каждое CRUD-действие оформляется отдельным workflow.

## Подготовка страницы
1. Создать страницу `my-recipes`.
2. Добавить заголовок `Мои рецепты`.
3. Добавить Repeating Group `RG Recipes`, Type of content = `Recipe`.
4. Добавить форму/Popup с полями title, cuisine, prep time, difficulty, ingredients, instructions, servings, favorite, photo.
5. В карточку списка добавить `Изменить` и `Удалить`.

## READ — чтение
1. Создать Group `Group Recipe List`.
2. Создать custom state `recipes_list`, type `Recipe`, включить `This state is a list`.
3. Data source Repeating Group: `Group Recipe List's recipes_list`.
4. Workflow `When my-recipes page is loaded` → Set state:
   - Element: `Group Recipe List`
   - State: `recipes_list`
   - Value: `Search for Recipes:sorted by Created Date descending`
5. Добавить кнопку `Обновить список`.
6. Workflow кнопки → Set state `recipes_list = Search for Recipes`.
7. Дополнительно можно добавить поиск по title с constraint `title contains Search title's value`.

Что происходит: Bubble ищет записи в базе и передаёт список в Repeating Group.

## CREATE — создание
1. Кнопка `Добавить рецепт` открывает Popup.
2. Кнопка `Сохранить` запускает отдельный workflow.
3. Action: Data → Create a new thing → Type `Recipe`.
4. Заполнить поля динамическими значениями соответствующих Input.
5. После создания сбросить поля, закрыть Popup и обновить `recipes_list`.
6. Не выполнять Create, если обязательное поле Title пустое.

Что происходит: Bubble создаёт новую запись в собственной базе.

## UPDATE — изменение
1. Кнопка `Изменить` в ячейке Repeating Group выбирает `Current cell's Recipe`.
2. Сохранить выбранную запись в custom state `selected_recipe` (type Recipe).
3. Открыть Popup редактирования, Initial content полей взять из `selected_recipe`.
4. Кнопка `Сохранить изменения` запускает отдельный workflow.
5. Action: Data → Make changes to a thing.
6. Thing to change: `selected_recipe`; поля заполнить значениями Input.
7. Закрыть Popup и обновить список.

Что происходит: меняются поля существующей записи; новая запись не создаётся.

## DELETE — удаление
1. Кнопка `Удалить` выбирает `Current cell's Recipe`, сохраняет его в `selected_recipe` и показывает Popup подтверждения.
2. Кнопка `Подтвердить удаление` запускает отдельный workflow.
3. Action: Data → Delete a thing.
4. Thing to delete: `selected_recipe`.
5. Закрыть Popup и обновить список.

Что происходит: выбранная запись удаляется из базы Bubble.

## Проверка Preview
1. Создать `Тестовый рецепт`.
2. Убедиться, что он появился в списке.
3. Изменить название на `Тестовый рецепт — изменён`.
4. Убедиться, что обновилась существующая запись.
5. Удалить запись и проверить, что она исчезла.

Скриншоты: `08-workflow-create.png`, `09-workflow-create.png`, `10-workflow-update.png`, `10-workflow-delete.png`.

Примечание: на странице 5 PDF сначала указан `08-workflow-create.png` для проверки Preview, затем `09-workflow-create.png` в перечне скриншотов. Сохраняй оба снимка с разным содержанием.
