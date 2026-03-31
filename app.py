# app.py - Flask web application with SQLite database

from flask import Flask, render_template, request, redirect, url_for, session
from database import init_db, get_connection
from datetime import datetime

app = Flask(__name__)
app.secret_key = "farmkey123"

# Initialize database when app starts
init_db()

# --- LOGIN ---
@app.route("/", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        conn = get_connection()
        user = conn.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        ).fetchone()
        conn.close()
        if user:
            session["user"] = user["username"]
            session["role"] = user["role"]
            return redirect(url_for("dashboard"))
        error = "Invalid username or password!"
    return render_template("login.html", error=error)

# --- DASHBOARD ---
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    conn = get_connection()
    produce   = conn.execute("SELECT * FROM produce").fetchall()
    sales     = conn.execute("SELECT * FROM sales").fetchall()
    expenses  = conn.execute("SELECT * FROM expenses").fetchall()
    customers = conn.execute("SELECT * FROM customers").fetchall()
    conn.close()

    total_sales    = sum(s["total"] for s in sales)
    total_expenses = sum(e["amount"] for e in expenses)
    profit         = total_sales - total_expenses

    return render_template("dashboard.html",
        user=session["user"], role=session["role"],
        produce=produce, sales=sales,
        expenses=expenses, customers=customers,
        total_sales=total_sales,
        total_expenses=total_expenses,
        profit=profit)

# --- ADD PRODUCE ---
@app.route("/produce/add", methods=["POST"])
def add_produce():
    if "user" not in session:
        return redirect(url_for("login"))
    conn = get_connection()
    conn.execute(
        "INSERT INTO produce (id, name, quantity, price_per_kg, harvest_date) VALUES (?, ?, ?, ?, ?)",
        (request.form["id"], request.form["name"],
         float(request.form["quantity"]), float(request.form["price"]),
         request.form["date"])
    )
    conn.commit()
    conn.close()
    return redirect(url_for("dashboard"))

# --- DELETE PRODUCE ---
@app.route("/produce/delete/<id>")
def delete_produce(id):
    if "user" not in session:
        return redirect(url_for("login"))
    conn = get_connection()
    conn.execute("DELETE FROM produce WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("dashboard"))

# --- RECORD SALE ---
@app.route("/sales/add", methods=["POST"])
def add_sale():
    if "user" not in session:
        return redirect(url_for("login"))
    conn = get_connection()
    produce_id = request.form["produce_id"]
    qty = float(request.form["quantity"])
    produce = conn.execute(
        "SELECT * FROM produce WHERE id=?", (produce_id,)
    ).fetchone()

    if produce and produce["quantity"] >= qty:
        total = qty * produce["price_per_kg"]
        conn.execute(
            "INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (request.form["sale_id"], produce_id, produce["name"],
             request.form["customer"], qty, produce["price_per_kg"],
             total, datetime.now().strftime("%Y-%m-%d %H:%M"))
        )
        conn.execute(
            "UPDATE produce SET quantity=quantity-? WHERE id=?",
            (qty, produce_id)
        )
        conn.commit()
    conn.close()
    return redirect(url_for("dashboard"))

# --- ADD EXPENSE ---
@app.route("/expenses/add", methods=["POST"])
def add_expense():
    if "user" not in session:
        return redirect(url_for("login"))
    conn = get_connection()
    conn.execute(
        "INSERT INTO expenses VALUES (?, ?, ?, ?, ?)",
        (request.form["id"], request.form["category"],
         request.form["description"], float(request.form["amount"]),
         datetime.now().strftime("%Y-%m-%d %H:%M"))
    )
    conn.commit()
    conn.close()
    return redirect(url_for("dashboard"))

# --- DELETE EXPENSE ---
@app.route("/expenses/delete/<id>")
def delete_expense(id):
    if "user" not in session:
        return redirect(url_for("login"))
    conn = get_connection()
    conn.execute("DELETE FROM expenses WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("dashboard"))

# --- ADD CUSTOMER ---
@app.route("/customers/add", methods=["POST"])
def add_customer():
    if "user" not in session:
        return redirect(url_for("login"))
    conn = get_connection()
    conn.execute(
        "INSERT INTO customers VALUES (?, ?, ?, ?)",
        (request.form["id"], request.form["name"],
         request.form["phone"], request.form["location"])
    )
    conn.commit()
    conn.close()
    return redirect(url_for("dashboard"))

# --- DELETE CUSTOMER ---
@app.route("/customers/delete/<id>")
def delete_customer(id):
    if "user" not in session:
        return redirect(url_for("login"))
    conn = get_connection()
    conn.execute("DELETE FROM customers WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("dashboard"))

# --- LOGOUT ---
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# --- EDIT PRODUCE ---
@app.route("/produce/edit/<string:id>", methods=["GET", "POST"])
def edit_produce(id):
    if "user" not in session:
        return redirect(url_for("login"))
    conn = get_connection()
    if request.method == "POST":
        conn.execute(
            "UPDATE produce SET name=?, quantity=?, price_per_kg=?, harvest_date=? WHERE id=?",
            (request.form["name"], float(request.form["quantity"]),
             float(request.form["price"]), request.form["date"], id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("dashboard"))
    produce = conn.execute("SELECT * FROM produce WHERE id=?", (id,)).fetchone()
    conn.close()
    return render_template("edit_produce.html", produce=produce)

# --- EDIT EXPENSE ---
@app.route("/expenses/edit/<string:id>", methods=["GET", "POST"])
def edit_expense(id):
    if "user" not in session:
        return redirect(url_for("login"))
    conn = get_connection()
    if request.method == "POST":
        conn.execute(
            "UPDATE expenses SET category=?, description=?, amount=? WHERE id=?",
            (request.form["category"], request.form["description"],
             float(request.form["amount"]), id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("dashboard"))
    expense = conn.execute("SELECT * FROM expenses WHERE id=?", (id,)).fetchone()
    conn.close()
    return render_template("edit_expense.html", expense=expense)

# --- EDIT CUSTOMER ---
@app.route("/customers/edit/<string:id>", methods=["GET", "POST"])
def edit_customer(id):
    if "user" not in session:
        return redirect(url_for("login"))
    conn = get_connection()
    if request.method == "POST":
        conn.execute(
            "UPDATE customers SET name=?, phone=?, location=? WHERE id=?",
            (request.form["name"], request.form["phone"],
             request.form["location"], id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("dashboard"))
    customer = conn.execute("SELECT * FROM customers WHERE id=?", (id,)).fetchone()
    conn.close()
    return render_template("edit_customer.html", customer=customer)
# --- CHANGE PASSWORD & USERNAME ---
@app.route("/change-password", methods=["GET", "POST"])
def change_password():
    if "user" not in session:
        return redirect(url_for("login"))
    message = None
    error = None
    if request.method == "POST":
        current = request.form["current_password"]
        new_username = request.form["new_username"].strip()
        new_pass = request.form["new_password"].strip()
        confirm  = request.form["confirm_password"].strip()

        conn = get_connection()

        # Verify current password
        user = conn.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (session["user"], current)
        ).fetchone()

        if not user:
            error = "Current password is incorrect!"
        elif len(new_username) < 3:
            error = "Username must be at least 3 characters!"
        elif new_pass and new_pass != confirm:
            error = "New passwords do not match!"
        elif new_pass and len(new_pass) < 6:
            error = "Password must be at least 6 characters!"
        else:
            # Check if new username is taken by someone else
            existing = conn.execute(
                "SELECT * FROM users WHERE username=? AND username!=?",
                (new_username, session["user"])
            ).fetchone()
            if existing:
                error = "That username is already taken!"
            else:
                if new_pass:
                    conn.execute(
                        "UPDATE users SET username=?, password=? WHERE username=?",
                        (new_username, new_pass, session["user"])
                    )
                else:
                    conn.execute(
                        "UPDATE users SET username=? WHERE username=?",
                        (new_username, session["user"])
                    )
                conn.commit()
                session["user"] = new_username  # Update session
                message = "✅ Profile updated successfully!"
        conn.close()
    return render_template("change_password.html", message=message, error=error)


# --- THIS MUST ALWAYS BE LAST ---
if __name__ == "__main__":
    app.run(debug=True)
