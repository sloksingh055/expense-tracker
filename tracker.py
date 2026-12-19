"""Expense Tracker — CLI with JSON storage and terminal charts.
Built by Slok Singh (Team Gladiatior).
"""
import json
from collections import defaultdict
from datetime import date
from pathlib import Path
DATA_FILE = Path(__file__).with_name("expenses.json")
def load_expenses():
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return []
    return []
def save_expenses(expenses):
    DATA_FILE.write_text(json.dumps(expenses, indent=2), encoding="utf-8")
def add_expense(expenses):
    try:
        amount = float(input("Amount: ₹"))
    except ValueError:
        print("⚠️ Please enter a number.")
        return
    category = input("Category (Food/Travel/Study/Other): ").strip() or "Other"
    note = input("Note: ").strip()
    expenses.append({"amount": amount, "category": category, "note": note, "date": str(date.today())})
    save_expenses(expenses)
    print(f"✅ Added ₹{amount:.2f} for {category}")
def list_expenses(expenses):
    if not expenses:
        print("No expenses yet. Add one!")
        return
    for i, e in enumerate(expenses, 1):
        print(f"{i}. {e['date']}  ₹{e['amount']:.2f}  [{e['category']}]  {e['note']}")
    print(f"Total: ₹{sum(e['amount'] for e in expenses):.2f}")
def summary(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    totals = defaultdict(float)
    for e in expenses:
        totals[e["category"]] += e["amount"]
    biggest = max(totals.values())
    print("\n📊 Spending by category")
    for category, total in sorted(totals.items(), key=lambda x: -x[1]):
        bar = "█" * max(1, round(total / biggest * 30))
        print(f"{category:<12} {bar} ₹{total:.2f}")
    print(f"{'TOTAL':<12} ₹{sum(totals.values()):.2f}")
def delete_expense(expenses):
    list_expenses(expenses)
    try:
        index = int(input("Number to delete: ")) - 1
        removed = expenses.pop(index)
        save_expenses(expenses)
        print(f"🗑️ Deleted ₹{removed['amount']:.2f} [{removed['category']}]")
    except (ValueError, IndexError):
        print("⚠️ Invalid number.")
def main():
    expenses = load_expenses()
    print("💸 Expense Tracker — by Slok Singh")
    while True:
        choice = input("\n1) Add  2) List  3) Summary  4) Delete  5) Quit\nChoice: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            summary(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            print("Goodbye! Save smart 💰")
            break
        else:
            print("Please choose 1-5.")
if __name__ == "__main__":
    main()
