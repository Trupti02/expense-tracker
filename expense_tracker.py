import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    try:
        amount = float(input("Enter expense amount: "))
        if amount <= 0:
            print("Amount must be greater than 0.")
            return
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Enter category (Food, Travel, Shopping, Bills, Other): ").strip()
    if not category:
        category = "Other"

    note = input("Enter a short note (optional): ").strip()
    date = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "date": date,
        "amount": amount,
        "category": category,
        "note": note
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\nYour Expenses")
    print("-" * 60)
    print(f"{'Date':<12}{'Amount':<12}{'Category':<15}Note")
    print("-" * 60)

    for expense in expenses:
        print(
            f"{expense['date']:<12}"
            f"Rs. {expense['amount']:<10}"
            f"{expense['category']:<15}"
            f"{expense['note']}"
        )


def show_total(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    total = sum(expense["amount"] for expense in expenses)
    print(f"\nTotal expenses: Rs. {total:.2f}")


def show_category_summary(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        category_totals[category] = category_totals.get(category, 0) + expense["amount"]

    print("\nCategory-wise expenses")
    print("-" * 40)

    for category, amount in sorted(category_totals.items(), key=lambda item: item[1], reverse=True):
        print(f"{category:<15} Rs. {amount:.2f}")


def delete_expense(expenses):
    if not expenses:
        print("No expenses available to delete.")
        return

    view_expenses(expenses)

    try:
        index = int(input("\nEnter the expense number to delete: ")) - 1

        if 0 <= index < len(expenses):
            removed = expenses.pop(index)
            save_expenses(expenses)
            print(f"Deleted expense: Rs. {removed['amount']:.2f} - {removed['category']}")
        else:
            print("Invalid expense number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    expenses = load_expenses()

    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add expense")
        print("2. View expenses")
        print("3. View total expenses")
        print("4. View category-wise summary")
        print("5. Delete an expense")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            show_category_summary(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Please select from 1 to 6.")


if __name__ == "__main__":
    main()