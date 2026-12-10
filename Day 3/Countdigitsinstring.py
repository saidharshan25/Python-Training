def count_digits(s):
    count = 0
    for ch in s:
        if ch.isdigit():
            count += 1
    return count
s = input("Enter a string: ")
print("Number of digits:", count_digits(s))