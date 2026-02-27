# Matrix multiplication of two 3x3 matrices using nested loops.
# Computes C[i][j] = sum over k of A[i][k] * B[k][j] for i,j in 0..2.
# Input matrices: matrix_A (3x3), matrix_B (3x3)
# Output: result_matrix (3x3) where result_matrix = matrix_A * matrix_B

matrix_A = [[1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]]

matrix_B = [[1, 4, 3],
            [5, 6, 7],
            [9, 3, 5]]

result_matrix = []  # Stores the resulting 3x3 matrix

# Outer loop: Iterate over rows of matrix_A (i from 0 to 2)
for i in range(len(matrix_A)):
    current_row = []  # Temporary list for the i-th row of the result
    
    # Middle loop: Iterate over columns of matrix_B (j from 0 to 2)
    for j in range(len(matrix_B[0])):
        dot_product = 0  # Accumulates sum of element-wise products for C[i][j]
        
        # Inner loop: Iterate over columns of matrix_A / rows of matrix_B (k from 0 to 2)
        for k in range(len(matrix_B)):
            # Standard matrix multiplication formula: add A[i][k] * B[k][j]
            dot_product += matrix_A[i][k] * matrix_B[k][j]
        
        current_row.append(dot_product)  # Add computed element to current row
    
    result_matrix.append(current_row)  # Add completed row to result matrix

print(result_matrix)  # Output: [[38, 25, 32], [83, 64, 77], [128, 103, 122]]
