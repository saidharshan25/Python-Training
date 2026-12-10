marks = [
    [80, 70, 90],
    [60, 75, 65],
    [88, 92, 85]
]
highest = 0
topper = 0
for i in range(len(marks)):
    total = sum(marks[i])
    if total > highest:
        highest = total
        topper = i + 1
print("Topper: Student", topper)
print("Highest total:", highest)