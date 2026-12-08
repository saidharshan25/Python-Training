sales=[1200,850,920,1500,700]
count=len(sales)
total=0
for sale in sales:
    total=total+sale
print("Average Sales:",total/count)
    