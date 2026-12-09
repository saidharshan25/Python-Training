numbers = [10, 20, 10, 30, 20, 10, 40]
frequency = {}
for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1
most_repeated = max(frequency, key=frequency.get)
print("Most Repeated:", most_repeated)
print("Frequency:", frequency[most_repeated])