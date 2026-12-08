roll_numbers = [101, 105, 102, 105, 103, 101]
unique = []
for num in roll_numbers:
    if num not in unique:
        unique.append(num)
print("Original Roll Numbers:", roll_numbers)
print("Unique Roll Numbers:", unique)
