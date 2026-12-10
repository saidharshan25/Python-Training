def dash_join(s):
    result = ""
    for ch in s:
        if result == "":
            result = ch
        else:
            result += "-" + ch
    return result
s = input("Enter a string: ")
print(dash_join(s))