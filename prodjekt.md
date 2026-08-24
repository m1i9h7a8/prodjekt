# Expense and Budget Tracker

## Що має виходити після кожного модуля

# Module 1. Python Basics + Git

**Теми:** синтаксис, змінні, умови, цикли, функції, Git basics

## Що зробити

Створити просту CLI-програму для обліку доходів та витрат.

## Мінімальний функціонал

Користувач може:

* додати дохід;
* додати витрату;
* переглянути всі транзакції;
* видалити транзакцію.

## Приклад CLI

```bash
python main.py
```

Меню:

```text
1. Add income
2. Add expense
3. Show transactions
4. Delete transaction
5. Exit
```

## Структура транзакції

```python
transaction = {
    "amount": 1000,
    "type": "income",
    "category": "Salary"
}
```

## Що практикуємо

* input()
* print()
* if/elif
* while
* functions
* lists/dicts

## Git

Repository:

```bash
git init
git add .
git commit -m "lesson 1-7 expense tracker"
```

## Результат модуля

CLI expense tracker без збереження даних.

треба додати перевірку балланса, скільки грошей зараз у гаманці взагалі
