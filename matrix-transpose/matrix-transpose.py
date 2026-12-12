import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    B = []
    n = len(A)
    m = len(A[0])
    for i in range(m):
        currRow = []
        for j in range(n):
            currRow.append(A[j][i])
        B.append(currRow)
    return B
