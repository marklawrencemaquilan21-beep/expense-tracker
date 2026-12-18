# Module 5 & 6 - Laboratory 6 (Installment 7): Remembers and Never Crashes
# Author: MARK LAWRENCE N. MAQUILAN
# A persistent, input-validated expense tracker backed by expense.csv.


def print_banner():
    print("=" * 40)
    print("\t EXPENSE TRACKER")
    print("\tYour wallet buddy.")
    print("=" * 40)

def print_menu():
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")

def print_footer(name):
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: MARK LAWRENCE N. MAQUILAN | Installment 7")
    print("=" * 40)

def calculate_tax(subtotal, tax_percent):
    return subtotal * (tax_percent / 100)

def size_message(amount):
    if amount > 200:
        return "Huge expense - Are you sure?"
    elif amount > 100:
        return "Big expense"
    elif amount > 50:
        return "Moderate expense"
    else:
        return "Small expense"
def ask_number(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print(" Please enter a valid number, e.g. 4.50")

def load_expenses():
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                cleaned = line.strip()
                if cleaned == "":
                    continue
                parts = cleaned.split(",")
                record = {
                    "item": parts[0],
                    "amount": float(parts[1]),
                    "category": parts[2]
                }
                expenses.append(record)
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses

def save_expenses(expenses):
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")

def add_expense(expenses):
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    record = {"item": item, "amount": amount, "category": category}
    expenses.append(record)
    save_expenses(expenses)
    print(f"  {size_message(amount)}")

def show_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f" {number}. {expense['item']} ({expense['category']}) - ${expense['amount']:.2f}")
            number += 1

def show_total(expenses, tax_percent, budget):
    count = len(expenses)
    subtotal = 0.0
    for expense in expenses:
        subtotal += expense['amount']

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget

    print(f" Expenses:\t{count}")
    print(f" Subtotal:\t${subtotal:.2f}")
    print(f" Tax {tax_percent}%:\t${tax:.2f}")
    print(f" Grand total:\t${total:.2f}")

    if over_budget:
        over_amount = total - budget
        print(f" Over budget by:\t${over_amount:.2f}!")
    elif total > (0.90 * budget):
        left = budget - total
        print(f" Careful: only ${left:.2f} left.")
    else:
        left = budget - total
        print(f" Within budget. ${left:.2f} left.")

def main():
    print_banner()
    expenses = load_expenses()

    name = input("What is your name? ").strip().title()
    tax_percent = ask_number("Tax rate (%)? ")
    budget = ask_number("Your budget? ")
    print(f"\nWelcome, {name}!")

    while True:
        print_menu()
        choice = input ("\nChoose 1-4: ").strip().strip()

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
            print(" Please choose a valid option (1-4).")

main()
