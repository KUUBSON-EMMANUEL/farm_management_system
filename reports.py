# reports.py - Generates reports and calculates profit/loss

import data
from datetime import datetime

def total_sales_amount():
    return sum(s["total"] for s in data.sales)

def total_expenses_amount():
    return sum(e["amount"] for e in data.expenses)

def profit_loss_summary():
    print("\n--- 📊 Profit & Loss Summary ---")

    total_sales = total_sales_amount()
    total_expenses = total_expenses_amount()
    profit_loss = total_sales - total_expenses

    print(f"\n{'Total Sales Revenue:':<30} GHS {total_sales:.2f}")
    print(f"{'Total Expenses:':<30} GHS {total_expenses:.2f}")
    print("-" * 40)

    if profit_loss >= 0:
        print(f"{'NET PROFIT:':<30} GHS {profit_loss:.2f} ✅")
    else:
        print(f"{'NET LOSS:':<30} GHS {abs(profit_loss):.2f} ❌")

def sales_report():
    print("\n--- 💰 Sales Report ---")
    if len(data.sales) == 0:
        print("No sales records found.")
        return

    print(f"{'ID':<8} {'Produce':<12} {'Customer':<15} {'Qty':<8} {'Total (GHS)':<12} {'Date'}")
    print("-" * 70)
    for s in data.sales:
        print(f"{s['id']:<8} {s['produce_name']:<12} {s['customer_name']:<15} {s['quantity_sold']:<8} {s['total']:<12.2f} {s['date']}")
    print("-" * 70)
    print(f"{'TOTAL SALES:':<45} GHS {total_sales_amount():.2f}")

def expenses_report():
    print("\n--- 📦 Expenses Report ---")
    if len(data.expenses) == 0:
        print("No expense records found.")
        return

    print(f"{'ID':<8} {'Category':<15} {'Description':<20} {'Amount (GHS)':<15} {'Date'}")
    print("-" * 75)
    for e in data.expenses:
        print(f"{e['id']:<8} {e['category']:<15} {e['description']:<20} {e['amount']:<15.2f} {e['date']}")
    print("-" * 75)
    print(f"{'TOTAL EXPENSES:':<44} GHS {total_expenses_amount():.2f}")

def produce_report():
    print("\n--- 🌱 Produce / Inventory Report ---")
    if len(data.produce) == 0:
        print("No produce records found.")
        return

    print(f"{'ID':<8} {'Crop':<15} {'Qty (kg)':<12} {'Price/kg (GHS)':<18} {'Value (GHS)'}")
    print("-" * 65)
    total_value = 0
    for p in data.produce:
        value = p["quantity"] * p["price_per_kg"]
        total_value += value
        print(f"{p['id']:<8} {p['name']:<15} {p['quantity']:<12} {p['price_per_kg']:<18} {value:.2f}")
    print("-" * 65)
    print(f"{'TOTAL INVENTORY VALUE:':<50} GHS {total_value:.2f}")

def full_report():
    print("\n" + "=" * 50)
    print("   🌾 FARM MANAGEMENT SYSTEM - FULL REPORT")
    print(f"   Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 50)
    produce_report()
    sales_report()
    expenses_report()
    profit_loss_summary()
    print("\n" + "=" * 50)
    print("           END OF REPORT")
    print("=" * 50)

def reports_menu():
    while True:
        print("\n--- 📊 Reports ---")
        print("1. Profit & Loss Summary")
        print("2. Sales Report")
        print("3. Expenses Report")
        print("4. Produce / Inventory Report")
        print("5. Full Report")
        print("6. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            profit_loss_summary()
        elif choice == "2":
            sales_report()
        elif choice == "3":
            expenses_report()
        elif choice == "4":
            produce_report()
        elif choice == "5":
            full_report()
        elif choice == "6":
            break
        else:
            print("❌ Invalid option. Try again.")