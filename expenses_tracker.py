print("================================")
print("       PERSONAL EXPENSE TRACKER")
print("================================")
print("1. Add Income")
print("2. Add Expenses")
print("3. View Balance")
print("4. View Transaction")
print("5. Exit")

income = 0
expense = 0
transaction = []
while True:
    print("\n1. Add income")
    print("\n2. Add expense")
    print("\n3. View Balance")
    print("\n4. View Transaction")
    print("\n5. Exit")
    choice = input("\nEnter your choice:").strip()
    if choice == "1":
        amount = float(input("Enter your income amount: "))
        income = income + amount
        transaction.append("Income: " + str(amount))
        print("Income added succesfully!")
        with open("transaction.txt", "a") as file:
            file.write("Income: "+ str(amount) + "\n")
    elif choice == "2":
        amount = float(input("Enter expenses amount: "))
        expense = expense + amount
        print("Expenses added successfully!")
        transaction.append("Expense: " + str(amount))
        with open("Transaction.txt", "a") as file:
            file.write("Expense: " + str(amount) + "\n")
    elif choice == "3":
        balance = income - expense
        print("Total Income:", income)
        print("Total Expense:", expense)
        print("Remaining Balance:", balance)
    
    elif choice == "5":
        print("Thank you for using Expense Tracker1 ")
        break
    elif choice == "4":
        print("\n===== TRANSACTION HISTORY =====")

    if len(transaction) == 0:
        print("No transactions found.")
    else:
        for item in transaction:
            print(item)

       