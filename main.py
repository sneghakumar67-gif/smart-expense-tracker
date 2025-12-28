from user import User
from expense import Expense
from expense_manager import ExpenseManager
from report import CategoryReport

def main():
    print("💰 Smart Expense Tracker")

    name = input("Enter your name: ")
    budget = float(input("Enter monthly budget: "))
    user = User(name, budget)

    manager = ExpenseManager()
    report = CategoryReport()

    while True:
        print("\n1. Add Expense")
        print("2. View Total Expense")
        print("3. View Category Report")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            amount = float(input("Amount: "))
            category = input("Category: ")
            note = input("Note: ")
            manager.add_expense(Expense(amount, category, note))
            print("✅ Expense added")

        elif choice == "2":
            total = manager.get_total_expense()
            print(f"Total Spent: ₹{total}")
            if total > user.monthly_budget:
                print("⚠️ Budget Exceeded!")

        elif choice == "3":
            summary = report.generate(manager.expenses)
            for cat, amt in summary.items():
                print(f"{cat}: ₹{amt}")

        elif choice == "4":
            print("👋 Exiting...")
            break

        else:
            print("❌ Invalid option")

if __name__ == "__main__":
    main()
