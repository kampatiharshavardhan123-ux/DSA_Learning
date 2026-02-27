def zero_matrix(matrix):
    """
    Sets entire row and column to zero where original matrix has zeros.
    Uses first row/column as markers to avoid overwriting during scan.
    """
    if not matrix or not matrix[0]:
        return matrix
    
    rows, cols = len(matrix), len(matrix[0])
    first_row_zero = False
    first_col_zero = False
    
    # STEP 1: Check first row and column for zeros (use as markers)
    for j in range(cols):
        if matrix[0][j] == 0:
            first_row_zero = True
            break
    
    for i in range(rows):
        if matrix[i][0] == 0:
            first_col_zero = True
            break
    
    # STEP 2: Mark first row/column using original data
    for i in range(rows):
        if matrix[i][0] == 0:
            matrix[0][i] = 0  # Mark first row
    
    for j in range(cols):
        if matrix[0][j] == 0:
            matrix[j][0] = 0  # Mark first column
    
    # STEP 3: Zero out marked rows/columns (skip first row/col)
    for i in range(1, rows):
        for j in range(1, cols):
            # Check markers in first row and column
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0
    
    # STEP 4: Restore first row/column based on original flags
    if first_row_zero:
        for j in range(cols):
            matrix[0][j] = 0
    
    if first_col_zero:
        for i in range(rows):
            matrix[i][0] = 0
    
    return matrix

# Test
a = [
    [1, 1, 1, 1],
    [1, 0, 1, 1],
    [1, 1, 0, 1],
    [0, 1, 1, 1]
]

print("Original:", a)
zero_matrix(a)
print("Result:  ", a)
