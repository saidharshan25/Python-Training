marks = {
    "Arun": 85,
    "Bala": 70,
    "Charan": 95,
    "David": 80
}
sorted_marks = dict(
    sorted(marks.items(), key=lambda item: item[1])
)
print(sorted_marks)