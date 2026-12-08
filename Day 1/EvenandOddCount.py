numbers = [12, 7, 9, 20, 5, 8]
even_count = 0
odd_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print("Even Count:", even_count)
print("Odd Count:", odd_count)
