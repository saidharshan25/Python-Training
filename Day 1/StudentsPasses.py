marks = [78, 45, 90, 33, 67, 82]
passed = 0
for mark in marks:
    if mark >= 60:
        passed += 1
print("Total Students:", len(marks))
print("Students Passed:", passed)
