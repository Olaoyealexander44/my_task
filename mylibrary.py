import numpy as np

def create_border_matrix(n):
    
    matrix = np.ones((n, n))
    matrix[1:-1, 1:-1] = 0
    return matrix


def min_max_normalise(arr):
   
    arr = np.array(arr)
    return (arr - arr.min()) / (arr.max() - arr.min())