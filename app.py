import json
from datetime import datetime
from pathlib import Path

DATA_FILE = Path("expenses.json")


def load_expenses():
    if DATA_FILE.exists():
        try:
            with DATA_FILE.open("r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("Warning: expenses.json is corrupted, starting fresh.")
            return []
    return []


def save_expenses(expenses):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    while True:
        try:
            amount_str = input("Enter amount (e.g. 12.50): ").strip()
            amount = float(amount_str)
            if amount <= 0:
                print("Amount must be positive.")
                continue
            break
        except ValueError:
            print("Invalid amount, try again.")

    category = input("Enter category (e.g. food, transport, fun): ").strip() or "uncategorized"
    note = input("Optional note (press Enter to skip): ").strip()

    expense = {
        "amount": amount,
        "category": category.lower(),
        "note": note,
        "timestamp": datetime.now().isoformat(timespec="seconds"),
    }
    expenses.append(expense)
    save_expenses(expenses)
    print("✅ Expense added!\n")


def list_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    print("\n=== All Expenses ===")
    for idx, e in enumerate(expenses, start=1):
        print(f"{idx}. ${e['amount']:.2f} | {e['category']} | {e['timestamp']}")
        if e.get("note"):
            print(f"   Note: {e['note']}")
    print()


def show_summary(expenses):
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    total = sum(e["amount"] for e in expenses)
    by_category = {}
    for e in expenses:
        cat = e["category"]
        by_category[cat] = by_category.get(cat, 0) + e["amount"]

    print("\n=== Summary ===")
    print(f"Total spent: ${total:.2f}")
    print("By category:")
    for cat, amt in by_category.items():
        print(f"  - {cat}: ${amt:.2f}")
    print()


def main():
    print("======================================")
    print("  Simple Expense Tracker (Python CLI) ")
    print("======================================\n")

    expenses = load_expenses()

    while True:
        print("Choose an option:")
        print("1) Add expense")
        print("2) List all expenses")
        print("3) Show summary")
        print("4) Exit")
        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")


if __name__ == "__main__":
    main()
