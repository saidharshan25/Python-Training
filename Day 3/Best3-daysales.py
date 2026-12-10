sales=[5,8,2,9,4,7]
best=0
for i in range(len(sales)-2):
    total=sales[i]+sales[i+1]+sales[i+2]
    if total>best:
        best=total
print("Highest 3-days Sales:",best)