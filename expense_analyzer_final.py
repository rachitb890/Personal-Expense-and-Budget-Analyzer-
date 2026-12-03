"""
Personal Expense and Budget Analyzer - Complete Final Project (Milestone 2)
Course: Computational Thinking and Programming (2026CSAE100)
Team: Rachit Bansal (S26CSEU0241), Gauri Singhal (S26CSEU0246),
      Prisha Trar (S26CSEU0233), Manan Goyal (S26CSEU0243)
Section: S3 | Bennett University
"""

import csv
import os
from datetime import datetime

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False

DATA_FILE = "expenses.csv"
BUDGET_FILE = "budgets.csv"

CATEGORIES = (
    "Food",
    "Transport",
    "Academics",
    "Hostel/Rent",
    "Entertainment",
    "Utilities",
    "Other",
)

DEFAULT_BUDGETS = {
    "Food": 4000.0,
    "Transport": 1500.0,
    "Academics": 2000.0,
    "Hostel/Rent": 8000.0,
    "Entertainment": 1500.0,
    "Utilities": 1000.0,
    "Other": 1000.0,
}


def initialize_files(data_file=DATA_FILE, budget_file=BUDGET_FILE):
    """Create starter CSV files for transactions and budgets if missing."""
    if not os.path.exists(data_file):
        sample_rows = [
            ["2026-09-02", "Income", "Allowance", 18000.0, "Monthly pocket money"],
            ["2026-09-03", "Expense", "Hostel/Rent", 7500.0, "Hostel mess and room fee"],
            ["2026-09-05", "Expense", "Food", 1450.0, "Canteen and snacks"],
            ["2026-09-08", "Expense", "Academics", 950.0, "Python book and lab manual"],
            ["2026-09-12", "Expense", "Transport", 620.0, "Metro and auto fare"],
            ["2026-09-15", "Expense", "Food", 2800.0, "Weekend outing and dinner"],
            ["2026-09-18", "Expense", "Entertainment", 1650.0, "Movie and concert ticket"],
            ["2026-10-01", "Income", "Allowance", 18000.0, "Monthly pocket money"],
            ["2026-10-03", "Expense", "Hostel/Rent", 7500.0, "Hostel mess and room fee"],
            ["2026-10-07", "Expense", "Food", 3200.0, "Daily meals and cafe"],
            ["2026-10-14", "Expense", "Academics", 1200.0, "Mid-sem exam printouts"],
            ["2026-10-20", "Expense", "Transport", 980.0, "Bus and cab rides"],
            ["2026-10-25", "Expense", "Utilities", 650.0, "Mobile recharge and laundry"],
            ["2026-11-01", "Income", "Allowance", 19000.0, "Monthly pocket money + bonus"],
            ["2026-11-02", "Expense", "Hostel/Rent", 7500.0, "Hostel mess and room fee"],
            ["2026-11-06", "Expense", "Food", 3650.0, "Canteen and group dinner"],
            ["2026-11-10", "Expense", "Academics", 1450.0, "Project binding and stationery"],
            ["2026-11-15", "Expense", "Transport", 1320.0, "Metro pass and auto"],
            ["2026-11-19", "Expense", "Entertainment", 1750.0, "Fest pass and movie"],
            ["2026-11-22", "Expense", "Utilities", 820.0, "Wi-Fi and laundry"],
        ]
        with open(data_file, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Type", "Category", "Amount", "Note"])
            writer.writerows(sample_rows)

    if not os.path.exists(budget_file):
        save_budgets(DEFAULT_BUDGETS, budget_file)


def load_budgets(budget_file=BUDGET_FILE):
    """Load category budget limits from CSV into a dictionary."""
    budgets = dict(DEFAULT_BUDGETS)
    if not os.path.exists(budget_file):
        save_budgets(budgets, budget_file)
        return budgets
    with open(budget_file, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                cat = row["Category"]
                limit = float(row["Monthly_Limit"])
                if cat in CATEGORIES and limit > 0:
                    budgets[cat] = limit
            except (KeyError, ValueError):
                continue
    return budgets


def save_budgets(budgets, budget_file=BUDGET_FILE):
    """Save category budget limits dictionary to CSV."""
    with open(budget_file, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Category", "Monthly_Limit"])
        for cat in CATEGORIES:
            writer.writerow([cat, f"{budgets.get(cat, 1000.0):.2f}"])


def load_transactions(data_file=DATA_FILE):
    """Read all transactions from CSV and return them as a list of dictionaries."""
    initialize_files(data_file, BUDGET_FILE)
    transactions = []
    with open(data_file, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                transactions.append({
                    "date": row["Date"],
                    "type": row["Type"],
                    "category": row["Category"],
                    "amount": float(row["Amount"]),
                    "note": row["Note"],
                })
            except (KeyError, ValueError):
                continue
    return transactions


def save_transaction(record, data_file=DATA_FILE):
    """Append a single validated transaction record to the CSV file."""
    with open(data_file, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            record["date"],
            record["type"],
            record["category"],
            f"{record['amount']:.2f}",
            record["note"],
        ])


def get_valid_date():
    """Prompt until a valid YYYY-MM-DD date is entered."""
    while True:
        date_str = input("Enter date (YYYY-MM-DD) [leave blank for today]: ").strip()
        if not date_str:
            return datetime.now().strftime("%Y-%m-%d")
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD (e.g., 2026-11-25).")


def get_valid_amount():
    """Prompt until a positive numeric amount is entered."""
    while True:
        raw = input("Enter amount (INR): ").strip()
        try:
            amount = float(raw)
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            return amount
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def choose_category():
    """Display categories and return the user's validated choice."""
    print("\nSelect Category:")
    for idx, cat in enumerate(CATEGORIES, start=1):
        print(f"  {idx}. {cat}")
    while True:
        choice = input(f"Choose (1-{len(CATEGORIES)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print("Invalid choice. Please enter a valid category number.")


def add_transaction(data_file=DATA_FILE):
    """Collect and save a new Income or Expense transaction."""
    print("\n--- Add New Transaction ---")
    while True:
        t_type = input("Type (1 for Expense, 2 for Income): ").strip()
        if t_type == "1":
            record_type = "Expense"
            category = choose_category()
            break
        elif t_type == "2":
            record_type = "Income"
            category = "Allowance/Income"
            break
        else:
            print("Please enter 1 for Expense or 2 for Income.")

    date_str = get_valid_date()
    amount = get_valid_amount()
    note = input("Short note/description: ").strip() or "-"

    record = {
        "date": date_str,
        "type": record_type,
        "category": category,
        "amount": amount,
        "note": note,
    }
    save_transaction(record, data_file)
    print(f"\nSaved: {record_type} of INR {amount:.2f} under '{category}' on {date_str}.")


def view_transactions(transactions, title="All Recorded Transactions"):
    """Print transactions in a formatted table."""
    print(f"\n--- {title} ---")
    if not transactions:
        print("No transactions found.")
        return

    print(f"{'Date':<12} {'Type':<10} {'Category':<18} {'Amount (INR)':>14}  {'Note'}")
    print("-" * 76)
    for item in transactions:
        print(
            f"{item['date']:<12} {item['type']:<10} {item['category']:<18} "
            f"{item['amount']:>14,.2f}  {item['note']}"
        )


def search_transactions(transactions):
    """Filter transactions by month (YYYY-MM) or category."""
    print("\n--- Search / Filter Transactions ---")
    print("1. Filter by Month (YYYY-MM)")
    print("2. Filter by Category")
    opt = input("Choose filter (1-2): ").strip()

    if opt == "1":
        months = sorted({t["date"][:7] for t in transactions})
        print(f"Available months: {', '.join(months)}")
        month = input("Enter month (YYYY-MM): ").strip()
        matched = [t for t in transactions if t["date"].startswith(month)]
        view_transactions(matched, title=f"Transactions for {month}")
    elif opt == "2":
        cat = choose_category()
        matched = [t for t in transactions if t["category"] == cat]
        view_transactions(matched, title=f"Transactions in '{cat}'")
    else:
        print("Invalid filter option.")


def update_budget_limit(budgets, budget_file=BUDGET_FILE):
    """Allow the user to customize the monthly limit for any category."""
    print("\n--- Current Monthly Category Budgets ---")
    for idx, cat in enumerate(CATEGORIES, start=1):
        print(f"  {idx}. {cat:<16} INR {budgets.get(cat, 1000.0):,.2f}")

    while True:
        choice = input(f"\nSelect category to update (1-{len(CATEGORIES)}, or 0 to cancel): ").strip()
        if choice == "0":
            return budgets
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            cat = CATEGORIES[int(choice) - 1]
            print(f"Updating budget for '{cat}' (current: INR {budgets[cat]:,.2f})")
            new_limit = get_valid_amount()
            budgets[cat] = new_limit
            save_budgets(budgets, budget_file)
            print(f"Updated '{cat}' monthly limit to INR {new_limit:,.2f}.")
            return budgets
        print("Invalid choice. Please enter a valid number.")


def compute_monthly_summary(transactions, budgets, month_filter=""):
    """Compute income, expenses, category totals, and rule-based alerts."""
    filtered = [
        t for t in transactions
        if not month_filter or t["date"].startswith(month_filter)
    ]
    if not filtered:
        return None

    total_income = sum(t["amount"] for t in filtered if t["type"] == "Income")
    total_expense = sum(t["amount"] for t in filtered if t["type"] == "Expense")
    net_balance = total_income - total_expense

    category_totals = {}
    for t in filtered:
        if t["type"] == "Expense":
            cat = t["category"]
            category_totals[cat] = category_totals.get(cat, 0.0) + t["amount"]

    alerts = []
    breakdown = []
    for cat, spent in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
        limit = budgets.get(cat, 1000.0)
        pct = (spent / limit) * 100 if limit > 0 else 0.0
        if pct > 100:
            status = "OVER BUDGET"
            alerts.append(f"Alert: '{cat}' exceeded its budget by INR {spent - limit:,.2f}.")
        elif pct >= 80:
            status = "NEAR LIMIT"
            alerts.append(f"Warning: '{cat}' reached {pct:.1f}% of its monthly limit.")
        else:
            status = "OK"
        breakdown.append((cat, spent, limit, pct, status))

    highest_cat = max(category_totals, key=category_totals.get) if category_totals else None
    savings_rate = (net_balance / total_income) * 100 if total_income > 0 else None
    if savings_rate is not None and savings_rate < 15:
        alerts.append("Suggestion: Savings rate is below 15%. Consider trimming non-essential expenses.")

    return {
        "period": month_filter if month_filter else "All Recorded Months",
        "total_income": total_income,
        "total_expense": total_expense,
        "net_balance": net_balance,
        "savings_rate": savings_rate,
        "breakdown": breakdown,
        "highest_cat": highest_cat,
        "highest_amt": category_totals.get(highest_cat, 0.0) if highest_cat else 0.0,
        "alerts": alerts,
    }


def format_summary_text(summary):
    """Format the computed summary dictionary into readable report text."""
    lines = [
        "================ MONTHLY EXPENSE & BUDGET SUMMARY ================",
        f"Period         : {summary['period']}",
        f"Total Income   : INR {summary['total_income']:,.2f}",
        f"Total Expenses : INR {summary['total_expense']:,.2f}",
        f"Net Balance    : INR {summary['net_balance']:,.2f}",
        "",
    ]
    if not summary["breakdown"]:
        lines.append("No expense entries found for this period.")
        return "\n".join(lines)

    lines.append("Category-wise Breakdown vs. Budget:")
    lines.append(f"{'Category':<16} {'Spent (INR)':>12} {'Budget (INR)':>13} {'Used %':>8}  {'Status'}")
    lines.append("-" * 68)
    for cat, spent, limit, pct, status in summary["breakdown"]:
        lines.append(f"{cat:<16} {spent:>12,.2f} {limit:>13,.2f} {pct:>7.1f}%  {status}")

    lines.append(f"\nHighest Spending Category: {summary['highest_cat']} (INR {summary['highest_amt']:,.2f})")
    if summary["savings_rate"] is not None:
        lines.append(f"Savings Rate: {summary['savings_rate']:.1f}% of total income")

    if summary["alerts"]:
        lines.append("\nRule-Based Budget Alerts & Suggestions:")
        for msg in summary["alerts"]:
            lines.append(f"  - {msg}")
    else:
        lines.append("\nRule-Based Budget Alerts: All categories are within budget.")
    lines.append("==================================================================")
    return "\n".join(lines)


def analyze_budget(transactions, budgets):
    """Display monthly budget summary in the console."""
    months = sorted({t["date"][:7] for t in transactions})
    print(f"\nAvailable months: {', '.join(months)}")
    month_filter = input("Enter month to analyze (YYYY-MM) or press Enter for all: ").strip()
    summary = compute_monthly_summary(transactions, budgets, month_filter)
    if summary is None:
        print("No transactions matched that period.")
        return
    print("\n" + format_summary_text(summary))


def generate_spending_chart(transactions, budgets, output_dir="."):
    """Create a horizontal bar chart comparing actual spending vs. budget."""
    if not HAS_MATPLOTLIB:
        print("Matplotlib is not installed. Skipping chart generation.")
        return None

    months = sorted({t["date"][:7] for t in transactions})
    print(f"\nAvailable months: {', '.join(months)}")
    month_filter = input("Enter month for chart (YYYY-MM) or press Enter for all: ").strip()
    summary = compute_monthly_summary(transactions, budgets, month_filter)
    if summary is None or not summary["breakdown"]:
        print("No expense data available for chart generation.")
        return None

    categories = [row[0] for row in summary["breakdown"]]
    spent_vals = [row[1] for row in summary["breakdown"]]
    budget_vals = [row[2] for row in summary["breakdown"]]

    y_pos = list(range(len(categories)))
    height = 0.36

    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=220)
    bars_spent = ax.barh([y - height / 2 for y in y_pos], spent_vals, height=height, label="Actual Spent", color="#2563eb")
    ax.barh([y + height / 2 for y in y_pos], budget_vals, height=height, label="Budget Limit", color="#cbd5e1")

    for bar, val in zip(bars_spent, spent_vals):
        ax.text(val + 120, bar.get_y() + bar.get_height() / 2, f"INR {val:,.0f}", va="center", fontsize=9, color="#1e293b")

    ax.set_yticks(y_pos)
    ax.set_yticklabels(categories, fontsize=10)
    ax.invert_yaxis()
    ax.set_xlabel("Amount (INR)", fontsize=10)
    ax.set_title(f"Category Spending vs. Monthly Budget ({summary['period']})", fontsize=12, fontweight="bold", pad=10)
    ax.set_xlim(0, max(spent_vals + budget_vals) * 1.22)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="lower right", frameon=True)
    plt.tight_layout()

    tag = month_filter if month_filter else "all"
    chart_path = os.path.join(output_dir, f"spending_chart_{tag}.png")
    fig.savefig(chart_path, dpi=220, bbox_inches="tight")
    plt.close(fig)
    print(f"Chart saved successfully to: {chart_path}")
    return chart_path


def export_summary_txt(transactions, budgets, output_dir="."):
    """Export the monthly summary report to a plain text file."""
    month_filter = input("\nEnter month to export (YYYY-MM) or press Enter for all: ").strip()
    summary = compute_monthly_summary(transactions, budgets, month_filter)
    if summary is None:
        print("No transactions matched that period.")
        return None

    tag = month_filter if month_filter else "all"
    out_path = os.path.join(output_dir, f"summary_report_{tag}.txt")
    with open(out_path, mode="w", encoding="utf-8") as file:
        file.write(format_summary_text(summary) + "\n")
    print(f"Report exported to: {out_path}")
    return out_path


def main():
    """Main interactive menu loop."""
    initialize_files()
    while True:
        print("\n=== Personal Expense & Budget Analyzer (Final Version) ===")
        print("1. Add Income / Expense")
        print("2. View All Transactions")
        print("3. Search / Filter Transactions")
        print("4. Update Category Budget Limit")
        print("5. Monthly Summary & Budget Analysis")
        print("6. Generate Spending Chart (PNG)")
        print("7. Export Monthly Summary (TXT)")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ").strip()
        transactions = load_transactions()
        budgets = load_budgets()

        if choice == "1":
            add_transaction()
        elif choice == "2":
            view_transactions(transactions)
        elif choice == "3":
            search_transactions(transactions)
        elif choice == "4":
            budgets = update_budget_limit(budgets)
        elif choice == "5":
            analyze_budget(transactions, budgets)
        elif choice == "6":
            generate_spending_chart(transactions, budgets)
        elif choice == "7":
            export_summary_txt(transactions, budgets)
        elif choice == "8":
            print("Exiting Personal Expense & Budget Analyzer. Goodbye!")
            break
        else:
            print("Invalid option. Please choose between 1 and 8.")


if __name__ == "__main__":
    main()