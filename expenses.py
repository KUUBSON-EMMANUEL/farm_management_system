# expenses.py - Records and manages farm expenses

import data
from datetime import datetime

def add_expense():
    print("\n--- 📦 Record an Expense ---")
    expense_id = input("Expense ID (e.g. E001): ")
    category = input("Category (e.g. Seeds, Fertilizer, Labour, Equipment): ")
    description = input("Description: ")
    amount = float(input("Amount (GHS): "))

    expense = {
        "id": expense_id,
        "category": category,
        "description": description,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    data.expenses.append(expense)
    print(f"✅ Expense of GHS {amount:.2f} recorded successfully!")

def view_expenses():
    print("\n--- 📋 All Expense Records ---")
    if len(data.expenses) == 0:
        print("No expense records found.")
    else:
        total_expenses = 0
        print(f"{'ID':<8} {'Category':<15} {'Description':<20} {'Amount (GHS)':<15} {'Date'}")
        print("-" * 75)
        for e in data.expenses:
            print(f"{e['id']:<8} {e['category']:<15} {e['description']:<20} {e['amount']:<15.2f} {e['date']}")
            total_expenses += e["amount"]
        print("-" * 75)
        print(f"{'TOTAL EXPENSES:':<44} GHS {total_expenses:.2f}")

def expenses_menu():
    while True:
        print("\n--- 📦 Expense Management ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            break
        else:
            print("❌ Invalid option. Try again.")