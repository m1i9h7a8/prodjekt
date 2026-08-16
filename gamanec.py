# робимо пустий список для зберігання наших транзакцій (словників)
transactions = []

while True:
    # створюємо меню
    print("\n1. Add income")
    print("2. Add expense")
    print("3. Show transactions")
    print("4. Delete transaction")
    print("5. Exit")

    choice = input("\nОберіть дію: ")

    # 1. додавання доходу
    if choice == "1":
        amount = float(input("Введіть суму доходу: ").replace(",", "."))
        category = input("Введіть категорію (наприклад, Salary): ")

        # створ.ємо словник транзакції
        new_transaction = {
            "amount": amount,
            "type": "income",
            "category": category,
        }
        # Добавляємо у в загальний список
        transactions.append(new_transaction)
        print("Дохід успішно додано!")

    # 2. додавання витрат
    elif choice == "2":
        amount = float(input("Введіть суму витрати: ").replace(",", "."))
        category = input("Введіть категорію (наприклад, Food): ")

        new_transaction = {
            "amount": amount,
            "type": "expense",
            "category": category,
        }
        transactions.append(new_transaction)
        print("Витрату успішно додано!")

    # 3. показати усі транзакції
    elif choice == "3":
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

    # 4. видалення транзакції
    elif choice == "4":
        print("\n--- Видалення транзакції ---")
        if len(transactions) == 0:
            print("Нічого видаляти, список порожній.")
        else:
            # питаєм номер який бачить користувач (1, 2, 3...)
            number_to_delete = int(input("Введіть номер пункту для видалення: "))
            # В Python індекси починаються 0, тому віднімаємо 1
            index_to_delete = number_to_delete - 1

            # видалення елементу .pop()
            removed = transactions.pop(index_to_delete)
            print(f"Транзакцію '{removed['category']}' успішно видалено!")

    # 5. вихід з програми
    elif choice == "5":
        print("До побачення!")
        break

    else:
        print("Неправильний вибір, спробуйте ще раз.")