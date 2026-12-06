while True:
    try:
        balance = float(input("Enter your total balance: "))
    except ValueError:
        print("Invalid input! Enter numbers only.")
    else:
        break


expenses = []

while True:
    try:
        amount = float(input("Enter your expenses: "))
    except ValueError:
        print("Invalid input! Enter numbers only.")
    else:
        expenses.append(amount)
    print("Expense added ! ")

    contin = str(input("Do you want to add another expenses (yes / no ): "))
    if contin == "no":
        break

print("======== ynour expenses ========\n")

i = 1

for expense in expenses :
    print(i,"Expense" ,  ":", expense)
    i = i + 1

total_spending = sum(expenses)


remaining_balance = balance - total_spending

print("Remaining balance " , remaining_balance)