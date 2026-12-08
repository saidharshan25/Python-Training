temperatures = [31, 29, 34, 36, 30]
highest = temperatures[0]
for temp in temperatures:
    if temp > highest:
        highest = temp
print("Temperatures:", temperatures)
print("Highest Temperature:", highest)
