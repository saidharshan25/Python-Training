temps = [1, 2, 3, 2, 3, 4, 5, 1]
current = 1
longest = 1
for i in range(1, len(temps)):
    if temps[i] > temps[i - 1]:
        current += 1
    else:
        current = 1
    if current > longest:
        longest = current
print("Longest rising streak:", longest)