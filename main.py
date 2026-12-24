# Personal Expense Tracker
# Version 1.0

expenses = []


def add_expense():
    name = input("What did you spend on? ")
    amount = float(input("Enter amount: KSh "))
    category = input("Enter category: ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print("Expense added successfully!")


def view_expenses():
    if not expenses:
        print("No expenses recorded yet.")
        return

    for expense in expenses:
        print(
            expense["name"],
            "- KSh", expense["amount"],
            "-", expense["category"]
        )


def show_total():
    total = sum(expense["amount"] for expense in expenses)
    print("Total spending: KSh", total)


def main():
    while True:
        print("\nPERSONAL EXPENSE TRACKER")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()