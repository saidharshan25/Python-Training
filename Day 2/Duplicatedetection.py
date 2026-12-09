numbers = [10, 20, 30, 20, 40]
if len(numbers) != len(set(numbers)):
    print("Duplicates Found")
else:
    print("No Duplicates")