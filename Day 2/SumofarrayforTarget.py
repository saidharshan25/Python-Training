prices = [2, 7, 11, 15]
target = 9
for i in range(len(prices)):
    for j in range(i + 1, len(prices)):
        if prices[i] + prices[j] == target:
            print("Positions:", i, j)