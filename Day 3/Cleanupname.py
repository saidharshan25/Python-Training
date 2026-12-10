def clean_name(name):
    return name.strip().title()
s = input("Enter your name: ")
print(clean_name(s))