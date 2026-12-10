def digit_sum(s):
    total = 0
    for ch in s:
        if ch.isdigit():
            total += int(ch)
    return total
s = input("Enter a string: ")
print("Digit sum:", digit_sum(s))