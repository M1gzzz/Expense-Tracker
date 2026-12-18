# Expense Tracker - Installment 7
# Miguel Inigo P. Frayna


def print_banner():
    """Print the tracker title and welcome message."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)
    print("\nWelcome! This is your personal expense tracker.\n")


def print_menu():
    """Print the four menu choices."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Print the exit message and author footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Miguel Inigo P. Frayna | Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on a subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the message for an expense's size."""
    if amount > 200:
        return "Huge expense - are you sure?"
    if amount > 100:
        return "Big expense."
    if amount > 50:
        return "Moderate expense."
    return "Small expense."


def ask_number(prompt):
    """Ask again until the answer can be converted to a float."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def load_expenses():
    """Read saved expense records and return them as a list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                fields = line.split(",")
                if len(fields) != 3:
                    continue
                try:
                    amount = float(fields[1])
                except ValueError:
                    continue
                expenses.append({
                    "item": fields[0],
                    "amount": amount,
                    "category": fields[2],
                })
    except FileNotFoundError:
        print("No saved expenses yet.")
        return expenses
    print(f"Loaded {len(expenses)} saved expenses.")
    return expenses


def save_expenses(expenses):
    """Rewrite the file with all current expense records."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def add_expense(expenses):
    """Ask for an expense and append its record to the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower().replace(",", "")
    expenses.append({"item": item, "amount": amount, "category": category})
    save_expenses(expenses)
    print(size_message(amount))


def show_expenses(expenses):
    """Print every numbered expense or an empty-list message."""
    if not expenses:
        print("No expenses yet.")
        return
    number = 1
    for expense in expenses:
        print(f"{number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals, and budget verdict."""
    count = 0
    subtotal = 0.0
    for expense in expenses:
        count += 1
        subtotal += expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    amount_diff = abs(budget - total)

    print("-" * 40)
    print("SUMMARY")
    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent:.1f}%):\t${tax:.2f}")
    print(f"Grand total:\t${total:.2f}")
    if total > budget:
        print(f"Over budget by ${amount_diff:.2f}!")
    elif total > 0.90 * budget:
        print(f"Careful: only ${amount_diff:.2f} left.")
    else:
        print(f"Within budget. ${amount_diff:.2f} left.")
    print("-" * 40)


def main():
    """Set up the tracker and run its menu until exit."""
    print_banner()
    expenses = load_expenses()
    name = input("\nWhat's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()
