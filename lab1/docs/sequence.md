# Sequence Diagram — оформление и оплата заказа

```mermaid
sequenceDiagram
    actor Customer as Клиент
    participant App as Веб-приложение
    participant Order as Сервис заказов
    participant Payment as Платёжный сервис
    participant Restaurant as Ресторан
    participant Notify as Сервис уведомлений

    Customer->>App: Выбирает блюда и отправляет заказ
    App->>Order: Создать черновик заказа
    Order->>Restaurant: Проверить наличие блюд
    Restaurant-->>Order: Вернуть результат проверки
    Order->>Payment: Запросить оплату

    alt Оплата одобрена
        Payment-->>Order: Подтверждение платежа
        Order->>Restaurant: Передать подтверждённый заказ
        Restaurant-->>Order: Подтвердить принятие заказа
        Order->>Notify: Записать и отправить уведомление о принятии
        Notify-->>App: Передать подтверждение отправки
        Order-->>App: Передать статус «Принят»
        App-->>Customer: Показать подтверждение
    else Оплата отклонена
        Payment-->>Order: Вернуть отказ
        Order-->>App: Передать ошибку оплаты
        App-->>Customer: Предложить повторить оплату или отменить заказ
    end
```
