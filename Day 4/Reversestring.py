def reverse_string(s):
    result = ""
    for ch in s:
        result = ch + result
    return result
s = input("Enter a string: ")
print("Reversed:", reverse_string(s))