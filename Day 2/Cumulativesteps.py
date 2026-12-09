steps = [3000, 4500, 2000, 5000]
total = 0
result = []
for day in steps:
    total += day
    result.append(total)
print("Daily cumulative steps:", result)