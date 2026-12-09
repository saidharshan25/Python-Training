numbers = list(map(int, input("Enter numbers: ").split()))
count = 0
for num in numbers:
    if num % 2 == 0:
        count += 1
print("Count of even numbers:", count)
