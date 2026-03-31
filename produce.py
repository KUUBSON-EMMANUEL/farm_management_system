# produce.py - Manages farm produce/inventory

import data

def add_produce():
    print("\n--- 🌱 Add New Produce ---")
    name = input("Crop name (e.g. Cabbage, Carrots): ").strip()
    quantity = float(input("Quantity (kg): "))
    price = float(input("Price per kg (GHS): "))

    produce_item = {
        "id": len(data.produce) + 1,
        "name": name,
        "quantity": quantity,
        "price_per_kg": price
    }

    data.produce.append(produce_item)
    print(f"✅ '{name}' added successfully!")


def view_produce():
    print("\n--- 📋 Farm Inventory ---")
    if len(data.produce) == 0:
        print("No produce records found.")
    else:
        print(f"{'ID':<5} {'Crop':<15} {'Quantity (kg)':<15} {'Price/kg (GHS)':<15}")
        print("-" * 50)
        for item in data.produce:
            print(f"{item['id']:<5} {item['name']:<15} {item['quantity']:<15} {item['price_per_kg']:<15}")


def update_produce():
    view_produce()
    if len(data.produce) == 0:
        return

    print("\n--- ✏️ Update Produce ---")
    try:
        prod_id = int(input("Enter Produce ID to update: "))
        for item in data.produce:
            if item["id"] == prod_id:
                new_qty = float(input(f"New quantity for '{item['name']}' (current: {item['quantity']}kg): "))
                new_price = float(input(f"New price per kg (current: GHS {item['price_per_kg']}): "))
                item["quantity"] = new_qty
                item["price_per_kg"] = new_price
                print(f"✅ '{item['name']}' updated successfully!")
                return
        print("❌ Produce ID not found.")
    except ValueError:
        print("❌ Please enter a valid number.")


def delete_produce():
    view_produce()
    if len(data.produce) == 0:
        return

    print("\n--- 🗑️ Delete Produce ---")
    try:
        prod_id = int(input("Enter Produce ID to delete: "))
        for item in data.produce:
            if item["id"] == prod_id:
                data.produce.remove(item)
                print(f"✅ Produce deleted successfully!")
                return
        print("❌ Produce ID not found.")
    except ValueError:
        print("❌ Please enter a valid number.")


def manage_produce():
    while True:
        print("\n--- 🌱 Produce Management ---")
        print("1. Add Produce")
        print("2. View All Produce")
        print("3. Update Produce")
        print("4. Delete Produce")
        print("5. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            add_produce()
        elif choice == "2":
            view_produce()
        elif choice == "3":
            update_produce()
        elif choice == "4":
            delete_produce()
        elif choice == "5":
            break
        else:
            print("❌ Invalid option. Try again.")