# customers.py - Manages customer/buyer records

import data

def add_customer():
    print("\n--- 👥 Add New Customer ---")
    customer_id = input("Customer ID (e.g. C001): ")
    name = input("Full Name: ")
    phone = input("Phone Number: ")
    location = input("Location/Town: ")

    customer = {
        "id": customer_id,
        "name": name,
        "phone": phone,
        "location": location,
        "total_purchases": 0  # Will update automatically when sales are made
    }

    data.customers.append(customer)
    print(f"✅ Customer '{name}' added successfully!")

def view_customers():
    print("\n--- 📋 All Customers ---")
    if len(data.customers) == 0:
        print("No customer records found.")
    else:
        print(f"{'ID':<8} {'Name':<20} {'Phone':<15} {'Location':<15} {'Total Purchases (GHS)'}")
        print("-" * 75)
        for c in data.customers:
            # Calculate total purchases from sales records
            total = sum(s["total"] for s in data.sales if s["customer_name"] == c["name"])
            print(f"{c['id']:<8} {c['name']:<20} {c['phone']:<15} {c['location']:<15} GHS {total:.2f}")

def search_customer():
    print("\n--- 🔍 Search Customer ---")
    keyword = input("Enter customer name or ID: ").lower()

    results = [c for c in data.customers if keyword in c["name"].lower() or keyword in c["id"].lower()]

    if len(results) == 0:
        print("❌ No customer found.")
    else:
        print(f"\n{'ID':<8} {'Name':<20} {'Phone':<15} {'Location'}")
        print("-" * 55)
        for c in results:
            print(f"{c['id']:<8} {c['name']:<20} {c['phone']:<15} {c['location']}")

def delete_customer():
    print("\n--- ❌ Delete Customer ---")
    customer_id = input("Enter Customer ID to delete: ")

    for c in data.customers:
        if c["id"] == customer_id:
            data.customers.remove(c)
            print(f"✅ Customer '{c['name']}' deleted successfully!")
            return

    print("❌ Customer ID not found.")

def customers_menu():
    while True:
        print("\n--- 👥 Customer Management ---")
        print("1. Add Customer")
        print("2. View All Customers")
        print("3. Search Customer")
        print("4. Delete Customer")
        print("5. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            add_customer()
        elif choice == "2":
            view_customers()
        elif choice == "3":
            search_customer()
        elif choice == "4":
            delete_customer()
        elif choice == "5":
            break
        else:
            print("❌ Invalid option. Try again.")