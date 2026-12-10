marks = [
    [80, 70, 90],
    [60, 75, 65],
    [88, 92, 85]
]
for i in range(len(marks)):
    total = sum(marks[i])
    print("Student", i + 1, "Total:", total)