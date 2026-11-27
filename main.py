import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime

# 1. Connect to Firestore
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

# Collections: categories and expenses (2 related tables)
# categories: id, name, budget
# expenses: id, category_id, amount, description, date

def add_category(name, budget):
    """CREATE - Add a new category"""
    doc = db.collection("categories").add({
        "name": name,
        "budget": float(budget)
    })
    print(f"Category added! ID: {doc[1].id} - {name} - Budget: {budget}")
    return doc[1].id

def add_expense(category_id, amount, description):
    """CREATE - Add a new expense linked to a category"""
    doc = db.collection("expenses").add({
        "category_id": category_id,
        "amount": float(amount),
        "description": description,
        "date": datetime.now().isoformat()
    })
    print(f"Expense added! ID: {doc[1].id}")
    return doc[1].id

def list_expenses():
    """READ - List all expenses with category name"""
    print("\n--- ALL EXPENSES ---")
    expenses = db.collection("expenses").stream()
    found = False
    for exp in expenses:
        found = True
        data = exp.to_dict()
        # Get category name (JOIN like in SQL)
        cat_doc = db.collection("categories").document(data["category_id"]).get()
        cat_name = cat_doc.to_dict()["name"] if cat_doc.exists else "Unknown"
        print(f"ID: {exp.id} | {cat_name} | {data['description']} | N{data['amount']} | {data['date'][:10]}")
    if not found:
        print("No expenses yet. Add one first.")

def list_categories():
    """READ - List all categories"""
    print("\n--- ALL CATEGORIES ---")
    cats = db.collection("categories").stream()
    for cat in cats:
        data = cat.to_dict()
        print(f"ID: {cat.id} | {data['name']} | Budget: N{data['budget']}")
    print("Copy a Category ID to use when adding an expense.")

def update_expense(expense_id, new_amount=None, new_description=None):
    """UPDATE - Update an expense"""
    ref = db.collection("expenses").document(expense_id)
    updates = {}
    if new_amount:
        updates["amount"] = float(new_amount)
    if new_description:
        updates["description"] = new_description
    if updates:
        ref.update(updates)
        print(f"Expense {expense_id} updated!")
    else:
        print("Nothing to update.")

def delete_expense(expense_id):
    """DELETE - Delete an expense"""
    db.collection("expenses").document(expense_id).delete()
    print(f"Expense {expense_id} deleted!")

def show_menu():
    print("\n===== BENIN EATS - EXPENSE TRACKER =====")
    print("1. Add Category")
    print("2. List Categories")
    print("3. Add Expense")
    print("4. List Expenses")
    print("5. Update Expense")
    print("6. Delete Expense")
    print("7. Exit")

# Main Loop
if __name__ == "__main__":
    while True:
        show_menu()
        choice = input("Choose (1-7): ")

        if choice == "1":
            name = input("Category name (e.g Food, Transport): ")
            budget = input("Monthly budget: ")
            add_category(name, budget)

        elif choice == "2":
            list_categories()

        elif choice == "3":
            list_categories()
            cat_id = input("Enter Category ID: ")
            amount = input("Amount: ")
            desc = input("Description (e.g Rice at Oba Market): ")
            add_expense(cat_id, amount, desc)

        elif choice == "4":
            list_expenses()

        elif choice == "5":
            list_expenses()
            exp_id = input("Enter Expense ID to update: ")
            amt = input("New amount (leave blank to keep): ")
            desc = input("New description (leave blank to keep): ")
            update_expense(exp_id, amt if amt else None, desc if desc else None)

        elif choice == "6":
            list_expenses()
            exp_id = input("Enter Expense ID to delete: ")
            delete_expense(exp_id)

        elif choice == "7":
            print("Bye! Data saved in Firestore.")
            break
        else:
            print("Invalid choice, try again.")