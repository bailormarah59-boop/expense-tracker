expenses = []

while True:
    item = input("Enter item (or 'done'): ")

    if item == "done":
        break

    amount = float(input("Amount: "))
    expenses.append(amount)

print("Expenses:", expenses)
print("Total spent:", sum(expenses))

