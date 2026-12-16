# Expense Tracker - Installment 6: every job a function
# Made by: YOUR NAME


def print_banner():
    print("=" * 40)
    print("            EXPENSE TRACKER")
    print("=" * 40)


def print_menu():
    print()
    print("1. Add an expense")
    print("2. View expenses")
    print("3. Show total")
    print("4. Exit")


def print_footer(name):
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: YOUR NAME  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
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


def add_expense(expenses):
    """Ask for one expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print(f"  {size_message(amount)}")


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
        print(f"  {number}. {item} ({category}):\t${amount}")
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
    print(f"  Subtotal:\t${round(subtotal, 2)}")
    print(f"  Tax ({tax_percent}%):\t${round(tax, 2)}")
    print(f"  Grand total:\t${round(grand_total, 2)}")
    if grand_total > budget:
        print(f"  Over budget by ${round(grand_total - budget, 2)}!")
    elif grand_total > budget * 0.9:
        print(f"  Careful: only ${round(budget - grand_total, 2)} left.")
    else:
        print(f"  Within budget. ${round(budget - grand_total, 2)} left.")


def main():
    """Run the expense tracker from start to finish."""
    expenses = []
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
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
            print("  Please choose 1, 2, 3 or 4.")


main()
