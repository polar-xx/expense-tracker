# Project: Expense Tracker | Installment 6 & 7
# Author: Almazar, John Leo
# A program that keeps track of expenses using functions and saves them to a file.


def print_banner():
    """Print the program header banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tTrack your daily spending")
    print("=" * 40)


def print_menu():
    """Print the main menu options."""
    print("\nMAIN MENU")
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. Show total spent")
    print("4. Exit")


def print_footer(name):
    """Print the program footer with the author name."""
    print("\n" + "-" * 40)
    print(f"Made by: {name}   |   Installment 7")
    print("-" * 40)


def ask_number(prompt):
    """Ask until the user types a valid number and return it as a float."""
    while True:
        try:
            value = input(prompt).strip()
            return float(value)
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message describing the size of the expense."""
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."


def load_expenses():
    """Load saved expenses from expenses.csv and return the list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                item = parts[0]
                amount = float(parts[1])
                category = parts[2]
                expenses.append({"item": item, "amount": amount, "category": category})
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Save all expenses to expenses.csv."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def add_expense(expenses):
    """Ask for expense details, append to list, save, and print size message."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expenses.append({"item": item, "amount": amount, "category": category})
    save_expenses(expenses)
    print(size_message(amount))


def show_expenses(expenses):
    """Print all stored expenses numbered."""
    if not expenses:
        print("No expenses yet.")
    else:
        for i, expense in enumerate(expenses, 1):
            print(f"  {i}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")


def show_total(expenses, tax_percent, budget):
    """Calculate and print totals, tax, and budget verdict."""
    subtotal = 0.0
    count = len(expenses)
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print("\n  SUMMARY")
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent:.0f}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if total > budget:
        print(f"  Over budget by ${abs(left):.2f}!")
    elif total > (budget * 0.90):
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the expense tracker program."""
    print_banner()

    expenses = load_expenses()

    name = input("\nEnter your name: ").strip().title()
    tax_percent = ask_number("Enter tax rate (as a whole number, e.g., 12): ")
    budget = ask_number("Enter your budget: ")
    print(f"Welcome, {name}!")

    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"\nGoodbye, {name}!")
        else:
            print("  Please choose 1, 2, 3 or 4.")

    print_footer(name)


if __name__ == "__main__":
    main()