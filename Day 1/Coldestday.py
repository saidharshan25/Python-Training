temperatures = [31, 29, 34, 36, 30]
coldest = temperatures[0]
for temp in temperatures:
    if temp < coldest:
        coldest = temp
print("Temperatures:", temperatures)
print("Coldest Temperature:", coldest)
