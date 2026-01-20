from storage import load_expenses ,save_expenses
from rules_storage import load_rules
from rule_engine import apply_rules
while True:
    expenses=load_expenses()
    rules = load_rules()
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Analyze Spending")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        print("Add Expense selected")
        date = input("Enter date (YYYY-MM-DD): ")
        available_categories = [rule["category"].capitalize() for rule in rules]
        print("Available categories:", ", ".join(available_categories))
        category = input("Enter category from above options: ").strip().lower()
        amount = float(input("Enter amount: "))
        note = input("Enter note: ")
        expense = {
            "date":date,
            "category":category,
            "amount":amount,
            "note":note
            }
        expenses.append(expense)
        save_expenses(expenses)
        print("Expense added")
    elif choice == "2":
        for exp in expenses:
            print(exp)
    elif choice=='3':
        apply_rules(expenses,rules)
    elif choice == "4":
        print("Exiting program")
        break
    else:
        print("Invalid choice")
