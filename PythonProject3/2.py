status = input("Введите код статуса заказа: ")

match status:
    case "pending":
        print("В ожидании")
        print("Заказ ожидает подтверждения")
        print("Примерное время: 1-2 часа")
    case "processing":
        print("В обработке")
        print("Заказ собирается на складе")
        print("Примерное время: 1 день")
    case "shipped":
        print("Отправлено")
        print("Заказ передан в доставку")
        print("Примерное время: 2-3 дня")
    case "delivered":
        print("Доставлено")
        print("Заказ уже у вас")
    case "cancelled":
        print("Отменено")
        print("Заказ был отменён")
    case _:
        print("Неизвестный статус заказа")