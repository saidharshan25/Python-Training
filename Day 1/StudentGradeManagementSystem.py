name = input("Enter student name: ")
mark1 = int(input("Enter mark 1: "))
mark2 = int(input("Enter mark 2: "))
mark3 = int(input("Enter mark 3: "))
total = mark1 + mark2 + mark3
average = total / 3
print("\n----- Student Result -----")
print("Student Name:", name)
print("Total Marks:", total)
print("Average:", average)
if mark1 < 35 or mark2 < 35 or mark3 < 35:
    print("Result: FAIL")
    print("Grade: F")
elif average >= 90:
    print("Result: PASS")
    print("Grade: A")
elif average >= 75:
    print("Result: PASS")
    print("Grade: B")
elif average >= 50:
    print("Result: PASS")
    print("Grade: C")
else:
    print("Result: FAIL")
    print("Grade: F")