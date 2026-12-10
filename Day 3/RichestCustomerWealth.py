n = int(input("Enter number of customers: "))
accounts = []
for i in range(n):
    row = list(map(int, input("Enter account balances: ").split()))
    accounts.append(row)
maximum = 0
for customer in accounts:
    total = sum(customer)
    if total > maximum:
        maximum = total
print("Customer accounts:", accounts)
print("Richest customer wealth:", maximum)