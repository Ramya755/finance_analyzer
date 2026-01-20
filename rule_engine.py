def apply_rules(expenses, rules):
    """
    Analyzes expenses against category-specific limits defined in rules.
    Prints warnings if limits are exceeded.
    """

    # Step 1: Calculate total spent per category
    category_totals = {}
    for exp in expenses:
        category = exp["category"].lower()  # normalize to lowercase
        category_totals[category] = category_totals.get(category, 0) + exp["amount"]

    if not category_totals:
        print("No expenses to analyze")
        return

    # Step 2: Apply rules
    violated = False
    for rule in rules:
        category = rule["category"].lower()
        limit = rule.get("limit", 0)  # default to 0 if missing

        spent = category_totals.get(category, 0)

        if spent > limit:
            violated = True
            print(f"⚠ Warning: {category.capitalize()} spending is {spent:.2f} (limit {limit})")
            if "message" in rule:
                print(f"   Tip: {rule['message']}")
        else:
            print(f"✅ {category.capitalize()} spending is within limit ({spent:.2f}/{limit})")

    if not violated:
        print("🎉 All expenses are within defined limits!")
