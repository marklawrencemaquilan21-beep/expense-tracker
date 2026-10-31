# Module 4 - Laboratory 5: The Menu Comes Alive
# Author: MARK LAWRENCE N. MAQUILAN
# A simple expense tracker that calculates, subtotal, average, tax, and budget.

author = "MARK LAWRENCE N. MAQUILAN"

print("=" * 40)
print("\t EXPENSE TRACKER")
print("\tYour wallet buddy.")
print("=" * 40)

name = input("\nWhat's your name? ")
tax_percent = float(input("\nTax rate %? "))
budget = float(input("How much is your budget? "))
print(f"Welcome, {name}!\n")

subtotal = 0
count = 0

while True:
    print("\nMAIN MENU")
    print("  [1] Add and expense")
    print("  [2] View all expense (coming soon)")
    print("  [3] Show total spent")
    print("  [4] Exit")

    choice = input("Choose 1-4: ")

    if choice == "1":
        amount = float(input("Amount? "))
        subtotal += amount
        count += 1

        if amount > 200:
            print("Huge expense.")
        elif amount > 100:
         print("Big expense. ")
        elif amount > 50:
            print("Moderate expense.")
        else:
            print("Small expense.")

    elif choice == "2":
        print("  Coming soon: the tracker can't remember each item yet.")

    elif choice == "3":
        tax = subtotal * (tax_percent / 100)
        total = subtotal + tax
        over_budget = total > budget

        print(f"  Expenses:     {count}")
        print(f"  Subtotal:     Php {subtotal:.2f}")
        print(f"  Tax ({tax_percent}%):\tPhp {tax:.2f}")
        print(f"  Grand total:  Php {total:.2f}")        

        if over_budget:
            over_amount = total - budget
            print(f"Over budget by Php {over_amount:.2f}!")
        elif total > (0.90 * budget):
            left = budget - total
            print(f"Careful: only Php {left:.2f} left.")
        else:
            left = budget - total
            print(f"Within budget. Php {left:.2f} left.")
    elif choice == "4":
        print(f"Goodbye, {name}!")
        break

    else:
        print("  Please choose 1,2,3,or 4.")

print("-" * 40)
print(f"Made by: {author} | Installment 5")
print("=" * 40)
