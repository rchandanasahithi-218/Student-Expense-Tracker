import csv
from datetime import date
from pathlib import Path

FILE = Path("expenses.csv")

def load_expenses():
    if not FILE.exists():
        return []
    with FILE.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def save_expense(amount, category, note):
    exists = FILE.exists()
    with FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not exists:
            writer.writerow(["date", "amount", "category", "note"])
        writer.writerow([date.today().isoformat(), f"{amount:.2f}", category, note])

def main():
    while True:
        print("\n=== Student Expense Tracker ===")
        print("1. Add expense\n2. View expenses\n3. Monthly summary\n4. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            try:
                amount = float(input("Amount (Rs): "))
                if amount <= 0:
                    raise ValueError
            except ValueError:
                print("Enter a valid positive amount.")
                continue
            category = input("Category (Food/Travel/Books/Other): ").strip() or "Other"
            note = input("Short note: ").strip()
            save_expense(amount, category, note)
            print("Expense saved.")
        elif choice == "2":
            rows = load_expenses()
            if not rows:
                print("No expenses recorded yet.")
            for row in rows:
                print(f'{row["date"]} | Rs {row["amount"]} | {row["category"]} | {row["note"]}')
        elif choice == "3":
            month = date.today().strftime("%Y-%m")
            rows = [r for r in load_expenses() if r["date"].startswith(month)]
            total = sum(float(r["amount"]) for r in rows)
            print(f"{month} total: Rs {total:.2f} ({len(rows)} entries)")
        elif choice == "4":
            print("Thank you!")
            break
        else:
            print("Please choose 1 to 4.")

if __name__ == "__main__":
    main()
