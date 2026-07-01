number = input("Введите номер напитка (1-5): ")
count = int(input("Введите количество порций: "))

match number:
    case "1":
        drink = "Кофе"
        price = 120
    case "2":
        drink = "Чай"
        price = 80
    case "3":
        drink = "Сок"
        price = 100
    case "4":
        drink = "Вода"
        price = 50
    case "5":
        drink = "Лимонад"
        price = 90
    case _:
        drink = None
        price = 0

if drink is None:
    print("Некорректный номер напитка")
else:
    total = price * count

    if count == 1:
        word = "порция"
    elif 2 <= count <= 4:
        word = "порции"
    else:
        word = "порций"

    print("Ваш заказ:")
    print(f"{drink} x {count} {word}")
    print(f"Цена за порцию: {price} руб.")
    print(f"Итого к оплате: {total} руб.")