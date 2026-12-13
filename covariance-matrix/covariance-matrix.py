import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    Xc = X - np.mean(X,axis = 0)
    Sigma = np.matmul(np.transpose(Xc),Xc) / (len(X) - 1) 
    return Sigma