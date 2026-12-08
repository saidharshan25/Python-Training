scores = [45, 88, 67, 90, 82]
highest = scores[0]
second = float('-inf')
for num in scores:
    if num > highest:
        second = highest
        highest = num
    elif num > second and num != highest:
        second = num
print("Highest Score:", highest)
print("Second Highest Score:", second)
