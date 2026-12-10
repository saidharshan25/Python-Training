matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
main_diagonal = 0
other_diagonal = 0
n = len(matrix)
for i in range(n):
    main_diagonal += matrix[i][i]
    other_diagonal += matrix[i][n - 1 - i]
print("Main diagonal sum:", main_diagonal)
print("Other diagonal sum:", other_diagonal)