def count_words(s):
    words = s.split()
    return len(words)
s = input("Enter a sentence: ")
print("Word count:", count_words(s))