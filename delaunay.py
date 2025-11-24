import numpy as np

from scipy.spatial import Delaunay

N = 16

P = np.random.random((N,2))

T = Delaunay(P).simplices

print(T)
