import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    n = len(v)
    D = np.zeros((n,n))
    for i in range(n):
        D[i, i] = v[i]
    return D