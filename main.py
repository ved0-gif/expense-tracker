def expense_tracker():
    expenses = []

    while True:
        print("\n----- Expense Tracker -----")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Expense")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            category = input("Enter category (Food, Travel, Shopping, etc.): ")
            amount = float(input("Enter amount: "))

            expense = {
                "category": category,
                "amount": amount
            }

            expenses.append(expense)
            print("Expense added successfully!")

        elif choice == "2":
            if not expenses:
                print("No expenses found.")
            else:
                print("\nExpenses:")
                for i, expense in enumerate(expenses, start=1):
                    print(
                        f"{i}. {expense['category']} - ₹{expense['amount']}"
                    )

        elif choice == "3":
            total = 0

            for expense in expenses:
                total += expense["amount"]

            print(f"\nTotal Expense = ₹{total}")

        elif choice == "4":
            print("Closing Expense Tracker...")
            break

        else:
            print("Invalid choice. Try again.")


expense_tracker()