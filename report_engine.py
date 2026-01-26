def monthly_report(expenses, month):
    category_totals = {}
    total = 0
    found = False

    # Step 1: Filter expenses by month
    for exp in expenses:
        if exp["date"].startswith(month):
            found = True
            category = exp["category"]
            amount = exp["amount"]

            total += amount

            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount

    if not found:
        print(f"No expenses found for {month}")
        return

    # Step 2: Print report
    print(f"\n📊 Monthly Report for {month}")
    print("-" * 30)

    for category, amount in category_totals.items():
        print(f"{category.capitalize()}: ₹{amount}")

    print("-" * 30)
    print(f"Total spent: ₹{total}")
