# sales.py - Records and manages sales transactions

import data
from datetime import datetime

def record_sale():
    print("\n--- 💰 Record a Sale ---")

    # Show available produce first
    if len(data.produce) == 0:
        print("❌ No produce available. Please add produce first.")
        return

    print("\nAvailable Produce:")
    for p in data.produce:
        print(f"  ID: {p['id']} | {p['name']} | {p['quantity']}kg available | GHS {p['price_per_kg']}/kg")

    print()
    sale_id = input("Sale ID (e.g. S001): ")
    produce_id = input("Enter Produce ID being sold: ")
    customer_name = input("Customer Name: ")
    quantity_sold = float(input("Quantity Sold (kg): "))

    # Find the produce
    for p in data.produce:
        if p["id"] == produce_id:
            # Check if enough stock
            if quantity_sold > p["quantity"]:
                print(f"❌ Not enough stock! Only {p['quantity']}kg available.")
                return

            # Calculate total
            total = quantity_sold * p["price_per_kg"]

            # Create sale record
            sale = {
                "id": sale_id,
                "produce_id": produce_id,
                "produce_name": p["name"],
                "customer_name": customer_name,
                "quantity_sold": quantity_sold,
                "price_per_kg": p["price_per_kg"],
                "total": total,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M")
            }

            data.sales.append(sale)

            # Reduce produce quantity
            p["quantity"] -= quantity_sold

            print(f"✅ Sale recorded! Total: GHS {total:.2f}")
            return

    print("❌ Produce ID not found.")

def view_sales():
    print("\n--- 📋 All Sales Records ---")
    if len(data.sales) == 0:
        print("No sales records found.")
    else:
        print(f"{'ID':<8} {'Produce':<12} {'Customer':<15} {'Qty':<8} {'Total (GHS)':<12} {'Date'}")
        print("-" * 70)
        for s in data.sales:
            print(f"{s['id']:<8} {s['produce_name']:<12} {s['customer_name']:<15} {s['quantity_sold']:<8} {s['total']:<12.2f} {s['date']}")

def sales_menu():
    while True:
        print("\n--- 💰 Sales Management ---")
        print("1. Record a Sale")
        print("2. View All Sales")
        print("3. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            record_sale()
        elif choice == "2":
            view_sales()
        elif choice == "3":
            break
        else:
            print("❌ Invalid option. Try again.")