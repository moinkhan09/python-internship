matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Transpose matrix using nested list comprehension
result = [[row[i] for row in matrix] for i in range(3)]

print("Transposed Matrix:")
for row in result:
    print(row)
