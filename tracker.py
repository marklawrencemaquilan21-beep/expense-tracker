# Module 3 - Laboratory 4: The Tracker Does Math
# Author: MARK LAWRENCE N. MAQUILAN
# A simple expense tracker that calculates, subtotal, average, tax, and budget.

author = "MARK LAWRENCE N. MAQUILAN"

print("=" * 40)
print("\t EXPENSE TRACKER")
print("\tYour wallet buddy.")
print("=" * 40)

print("MAIN MENU")
print(f"\t[1] {'Add an expense':<20} (coming soon)")
print(f"\t[2] {'View all expenses':<20} (coming soon)")
print(f"\t[3] {'Show total spent':<20} (coming soon)")
print(f"\t[4] {'Exit':<20} (coming soon)")


name = input("\nWhat's your name? ")
print(f"Welcome, {name}! Let's log your two expenses.\n")

subtotal = 0

item1 = input("What's your first expense? ")
amount1 = float(input(f"Amount of {item1}? "))
if amount1 > 200:
    print("Huge expense.")
elif amount1 > 100:
    print("Big expense. ")
elif amount1 > 50:
    print("Moderate expense.")
else:
    print("Small expense.")
subtotal += amount1

item2 = input("\nWhat's your second expense? ")
amount2 = float(input(f"Amount of {item2}? "))
if amount2 > 200:
    print("Huge expense.")
elif amount2 > 100:
    print("Big expense. ")
elif amount2 > 50:
    print("Moderate expense.")
else:
    print("Small expense.")
subtotal += amount2

if amount1 > 100 and amount2 > 100:
    print("Two big expenses!.")

average = subtotal / 2

tax_rate = float(input("\nTax rate %? "))
tax = subtotal * (tax_rate / 100)

total = subtotal + tax

budget = float(input("How much is your budget? "))
over_budget = total > budget

print("\n" + "-" * 40)
print("SUMMARY\n")
print(f"\t- {item1:<14}: Php {amount1}")
print(f"\t- {item2:<14}: Php {amount2}\n")
print(f"Subtotal\t\t: Php {subtotal:.2f}")
print(f"Average\t\t\t: Php {average:.2f}")
print(f"Tax ({tax_rate}%)\t\t: Php{tax:.2f}")
print(f"Grand total\t\t: Php {total:.2f}")

if over_budget:
    over_amount = total - budget
    print(f"Over budget by Php {over_amount:.2f}!")
elif total > (0.90 * budget):
    left = budget - total
    print(f"Careful: only Php {left:.2f} left.")
else:
    left = budget - total
    print(f"Within budget. Php {left:.2f} left.")

print("-" * 40)
print(f"Made by: {author} | Installment 3")
print("=" * 40)
