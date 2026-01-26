def montly_expense_expoter(expenses,month):
    current_expenses={}
    total=0
    for exp in expenses:
        if exp["date"].startswith(month):
            category=exp["category"]
            amount=exp["amount"]
        total+=amount
        if category in current_expenses:
            current_expenses[category]+=amount
        else:
            current_expenses[category]=amount
    if total==0:
        print("NO EXPENSES THIS MONTH")
    filename=f"monthly_expenses{month}".csv
    with open(filename,'w') as file:
        file.write("CATEGORY,AMOUNT/n")
        for category,amount in current_expenses.items():
            file.write(f"{category},{amount}")
        file.write(f"Total,{total}\n")
    print(f"📁 Report exported successfully as {filename}")
    

        
        