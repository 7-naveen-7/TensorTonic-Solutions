import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    n = len(v)
    D = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        D[i][i] = v[i]
    return D