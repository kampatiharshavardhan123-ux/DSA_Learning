# Define a 4x4 matrix
matrix = [
    [1, 2, 3, 10],
    [4, 5, 6, 11],
    [7, 8, 9, 12],
    [20, 21, 22, 23]
]

# Get the size of the matrix (number of rows)
num_rows = len(matrix)
num_cols = len(matrix[0])

# Transpose the matrix in place (only for square matrices)
for row_index in range(num_rows):
    for col_index in range(row_index, num_cols):
        # Swap elements across the diagonal
        matrix[row_index][col_index], matrix[col_index][row_index] = (
            matrix[col_index][row_index],
            matrix[row_index][col_index]
        )

# Print the transposed matrix
print(matrix)
