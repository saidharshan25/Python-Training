votes = [3, 1, 3, 2, 1, 3, 2]
frequency = {}
for num in votes:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
most_frequent = max(frequency, key=frequency.get)
print("Most frequent number:", most_frequent)
print("Number of times:", frequency[most_frequent])