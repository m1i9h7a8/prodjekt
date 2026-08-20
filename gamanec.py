# робимо пустий список для зберігання наших транзакцій (словників)
transactions = []

while True:
    # створюємо меню (пункти змістилися!)
    print("\n1. Show balance")
    print("2. Add income")
    print("3. Add expense")
    print("4. Show transactions")
    print("5. Delete transaction")
    print("6. Exit")

    choice = input("\nОберіть дію: ")

    # 1. ПЕРЕВІРКА БАЛАНСУ (Новий пункт)
    if choice == "1":
        print("\n--- Поточний баланс ---")
        total_income = 0
        total_expense = 0
        
        # Рахуємо всі гроші у списку
        for t in transactions:
            if t["type"] == "income":
                total_income += t["amount"]
            elif t["type"] == "expense":
                total_expense += t["amount"]
                
        balance = total_income - total_expense
        print(f"Загальний баланс: {balance} грн")
        print(f"(Всього доходів: {total_income} грн | Всього витрат: {total_expense} грн)")

    # 2. додавання доходу (був 1)
    elif choice == "2":
        amount = float(input("Введіть суму доходу: ").replace(",", "."))
        category = input("Введіть категорію (наприклад, Salary): ")

        # створюємо словник транзакції
        new_transaction = {
            "amount": amount,
            "type": "income",
            "category": category,
        }
        # Добавляємо у в загальний список
        transactions.append(new_transaction)
        print("Дохід успішно додано!")

    # 3. додавання витрат (був 2)
    elif choice == "3":
        amount = float(input("Введіть суму витрати: ").replace(",", "."))
        category = input("Введіть категорію (наприклад, Food): ")

        new_transaction = {
            "amount": amount,
            "type": "expense",
            "category": category,
        }
        transactions.append(new_transaction)
        print("Витрату успішно додано!")

    # 4. показати усі транзакції (був 3)
    elif choice == "4":
        print("\n--- Всі транзакції ---")
        if len(transactions) == 0:
            print("Список порожній.")
        else:
            # Перебираємо список за індексами, щоб бачити номери пунктів
            for index in range(len(transactions)):
                t = transactions[index]
                # показуємо номер (на 1 більше індекса), тип, категорію та сумму
                print(
                    f"{index + 1}. [{t['type']}] {t['category']}: {t['amount']} грн"
                )

    # 5. видалення транзакції (був 4)
    elif choice == "5":
        print("\n--- Видалення транзакції ---")
        if len(transactions) == 0:
            print("Нічого видаляти, список порожній.")
        else:
            # питаєм номер який бачить користувач (1, 2, 3...)
            number_to_delete = int(input("Введіть номер пункту для видалення: "))
            # В Python індекси починаються 0, тому віднімаємо 1
            index_to_delete = number_to_delete - 1

            # перевірка, чи існує такий номер у списку, щоб програма не падала
            if 0 <= index_to_delete < len(transactions):
                # видалення елементу .pop()
                removed = transactions.pop(index_to_delete)
                print(f"Транзакцію '{removed['category']}' успішно видалено!")
            else:
                print("Невірний номер пункту!")

    # 6. вихід з програми (був 5)
    elif choice == "6":
        print("До побачення!")
        break

    else:
        print("Неправильний вибір, спробуйте ще раз.")