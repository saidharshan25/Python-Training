python_club = ["Asha", "Ravi", "Meena", "Karan"]
ai_club = ["Meena", "Divya", "Ravi"]
both_clubs = []
for student in python_club:
    if student in ai_club:
        both_clubs.append(student)
print("Students in Both Clubs:", both_clubs)
