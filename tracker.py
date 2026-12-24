"""Expense tracker (EdVyro Python Task 1).

    python tracker.py add --date 2026-12-07 --category Food --amount 120 --note "Lunch"
    python tracker.py list
    python tracker.py summary --month 2026-12
    python tracker.py --file sample_data/expenses_sample.csv summary --month 2026-11

Replace every NotImplementedError. The command-line part (main) is done for you, except the summary printout.
"""
import argparse
import csv
import datetime
import sys

FIELDS = ["date", "category", "amount", "note"]
CATEGORIES = ["Food", "Travel", "Books", "Mobile", "Rent", "Fun", "Other"]
DEFAULT_FILE = "expenses.csv"


def parse_amount(text):
    """Return a positive float. Raise ValueError with a clear message if the text is empty,
    not a number, zero or negative. Ignore spaces around the number."""
    text = text.strip()
    if not text:
        raise ValueError("Amount cannot be empty.")
    try:
        amount = float(text)
    except ValueError:
        raise ValueError(f"'{text}' is not a number.")
    if not 0 < amount < float("inf"):
        raise ValueError("Amount must be a number more than zero.")
    return amount


def parse_date(text):
    """Accept YYYY-MM-DD only and return a datetime.date. Raise ValueError with a clear message otherwise."""
    try:
        return datetime.datetime.strptime(text.strip(), "%Y-%m-%d").date()
    except ValueError:
        raise ValueError(f"Invalid date '{text}': use YYYY-MM-DD.")


def load_expenses(path):
    """Return a list of dicts with keys FIELDS (amount as float).
    A file that does not exist yet means no expenses: return an empty list."""
    try:
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    except FileNotFoundError:
        return []
    for row in rows:
        row["amount"] = float(row["amount"])
    return rows


def save_expense(path, expense):
    """Append one expense dict to the CSV file, writing the header row if the file is new."""
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        text = ""
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if not text:
            writer.writeheader()
        elif not text.endswith("\n"):
            f.write("\n")
        writer.writerow(expense)


def month_summary(expenses, month):
    """month is 'YYYY-MM'. Return a dict:
    {"total": float, "by_category": {category: float}, "largest": the largest expense dict or None, "count": int}"""
    try:
        datetime.datetime.strptime(month, "%Y-%m")
    except ValueError:
        raise ValueError(f"Invalid month '{month}': use YYYY-MM.")
    selected = [e for e in expenses if e["date"].startswith(month + "-")]
    by_category = {}
    for e in selected:
        by_category[e["category"]] = by_category.get(e["category"], 0) + e["amount"]
    return {
        "total": sum(e["amount"] for e in selected),
        "by_category": by_category,
        "largest": max(selected, key=lambda e: e["amount"], default=None),
        "count": len(selected),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Track daily expenses.")
    parser.add_argument("--file", default=DEFAULT_FILE, help="CSV file to use (default: expenses.csv)")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="add an expense")
    add.add_argument("--date", default=datetime.date.today().isoformat(), help="YYYY-MM-DD (default: today)")
    add.add_argument("--category", required=True, choices=CATEGORIES)
    add.add_argument("--amount", required=True)
    add.add_argument("--note", default="")
    sub.add_parser("list", help="list all expenses")
    summary = sub.add_parser("summary", help="summary for one month")
    summary.add_argument("--month", required=True, help="YYYY-MM")
    args = parser.parse_args(argv)
    try:
        if args.command == "add":
            expense = {"date": parse_date(args.date).isoformat(), "category": args.category,
                       "amount": parse_amount(args.amount), "note": args.note}
            save_expense(args.file, expense)
            print(f"Saved: {expense['date']}  {expense['category']}  Rs {expense['amount']:.2f}")
        elif args.command == "list":
            for e in load_expenses(args.file):
                print(f"{e['date']}  {e['category']:<8} Rs {e['amount']:>9.2f}  {e['note']}")
        else:
            result = month_summary(load_expenses(args.file), args.month)
            print(f"Summary for {args.month} ({result['count']} expenses)")
            if result["count"] == 0:
                print("No expenses found.")
            else:
                print(f"Total spent: Rs {result['total']:.2f}")
                print("By category:")
                for name, amount in sorted(result["by_category"].items(), key=lambda x: x[1], reverse=True):
                    print(f"  {name:<8} Rs {amount:>9.2f}")
                big = result["largest"]
                print(f"Largest: {big['date']}  {big['category']}  Rs {big['amount']:.2f}  {big['note']}")
    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
