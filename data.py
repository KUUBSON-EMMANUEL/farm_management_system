# data.py - Central data storage for the Farm Management System

# Users (for login)
users = [
    {"username": "admin", "password": "admin123", "role": "admin"},
    {"username": "owner", "password": "owner123", "role": "owner"},
    {"username": "worker", "password": "worker123", "role": "worker"},
]

# Farm produce/inventory
produce = []

# Sales records
sales = []

# Expense records
expenses = []

# Customer records
customers = []

# Currently logged in user
current_user = None