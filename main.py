import numpy as np
import mylibrary as ml

# Task B1
B1 = ml.create_border_matrix(5)

print(B1)


# Task B2
raw = np.array([10, 25, 4, 87, 56, 33, 72, 19])

B2 = ml.min_max_normalise(raw)

print(B2)