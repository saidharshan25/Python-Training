def count_char(s, ch):
    count = 0
    for c in s:
        if c == ch:
            count += 1
    return count
s = input("Enter a string: ")
ch = input("Enter character: ")
print(count_char(s, ch))