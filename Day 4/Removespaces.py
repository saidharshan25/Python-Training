def remove_spaces(s):
    result = ""
    for ch in s:
        if ch != " ":
            result += ch
    return result
s = input("Enter a string: ")
print(remove_spaces(s))