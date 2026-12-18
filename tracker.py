# Expense Tracker - Installment 6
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
    print("Made by: Miguel Inigo P. Frayna | Installment 6")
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


def add_expense(expenses):
    """Ask for an expense and append its record to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))


def show_expenses(expenses):
    """Print every numbered expense or an empty-list message."""
    if not expenses:
        print("No expenses yet.")
        return
    for number, expense in enumerate(expenses, 1):
        print(f"{number}. {expense['item']} ({expense['category']}):\t$" + str(expense["amount"]))


def show_total(expenses, tax_percent, budget):
    """Print the count, totals, and budget verdict."""
    count = len(expenses)
    subtotal = sum(expense["amount"] for expense in expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    amount_diff = abs(budget - total)

    print("-" * 40)
    print("SUMMARY")
    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t$" + str(subtotal))
    print(f"Tax ({tax_percent:.1f}%):\t$" + str(tax))
    print(f"Grand total:\t$" + str(total))
    if total > budget:
        print(f"Over budget by $" + str(amount_diff) + "!")
    elif total > 0.90 * budget:
        print(f"Careful: only $" + str(amount_diff) + " left.")
    else:
        print(f"Within budget. $" + str(amount_diff) + " left.")
    print("-" * 40)


def main():
    """Set up the tracker and run its menu until exit."""
    print_banner()
    name = input("\nWhat's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    expenses = []
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ")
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
