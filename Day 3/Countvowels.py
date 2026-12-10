ydef count_vowels(s):
    count = 0
    for ch in s:
        if ch in "aeiouAEIOU":
            count += 1
    return count
s = input("Enter a string: ")
print("Vowels:", count_vowels(s))