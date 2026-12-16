# Expense Tracker - Installment 7: remembers and never crashes
# Made by: Mark Joshua L. Apor


def print_banner():
    """Print the welcome banner."""
    print("=" * 40)
    print("            EXPENSE TRACKER")
    print("=" * 40)


def print_menu():
    """Print the four menu choices."""
    print()
    print("1. Add an expense")
    print("2. View expenses")
    print("3. Show total")
    print("4. Exit")


def print_footer(name):
    """Say goodbye and print the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Mark Joshua L. Apor  |  Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax for the subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message that describes the size of an amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask until the user types a number, then return it as a float."""
    while True:
        answer = input(prompt).strip()
        try:
            return float(answer)
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Read expenses.csv and return the list of saved expenses."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                if line.strip() == "":
                    continue
                parts = line.strip().split(",")
                item = parts[0]
                amount = float(parts[1])
                category = parts[2]
                expense = {"item": item, "amount": amount,
                           "category": category}
                expenses.append(expense)
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Write every expense to expenses.csv, replacing the old file."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            item = expense["item"]
            amount = expense["amount"]
            category = expense["category"]
            file.write(f"{item},{amount},{category}\n")


def add_expense(expenses):
    """Ask for one expense, add it to the list and save the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower().replace(",", "")
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print(f"  {size_message(amount)}")
    save_expenses(expenses)


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    number = 1
    for expense in expenses:
        item = expense["item"]
        category = expense["category"]
        amount = expense["amount"]
        print(f"  {number}. {item} ({category}):\t${amount:.2f}")
        number = number + 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal = subtotal + expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${grand_total:.2f}")
    if grand_total > budget:
        print(f"  Over budget by ${grand_total - budget:.2f}!")
    elif grand_total > budget * 0.9:
        print(f"  Careful: only ${budget - grand_total:.2f} left.")
    else:
        print(f"  Within budget. ${budget - grand_total:.2f} left.")


def main():
    """Run the expense tracker from start to finish."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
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
            print("  Please choose 1, 2, 3 or 4.")


main()
