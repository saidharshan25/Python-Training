candies = list(map(int, input("Enter candies: ").split()))
extraCandies = int(input("Enter extra candies: "))
maximum = max(candies)
result = []
for candy in candies:
    if candy + extraCandies >= maximum:
        result.append(True)
    else:
        result.append(False)
print("Candies:", candies)
print("Extra candies:", extraCandies)
print("Result:", result)