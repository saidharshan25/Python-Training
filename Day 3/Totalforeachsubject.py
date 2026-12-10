marks = [
    [80, 70, 90],
    [60, 75, 65],
    [88, 92, 85]
]

for j in range(3):
    total = 0

    for i in range(3):
        total += marks[i][j]

    print("Subject", j + 1, "Total:", total)