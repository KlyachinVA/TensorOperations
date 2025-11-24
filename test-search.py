import numpy as np

A = np.array([7,-1,3,-2,0,4,8,3])
A.sort()
k = A.searchsorted(6)
print(A[k-1],A[k])

B = np.array([[2,-1,5],[3,11,0],[-7,3,1],[2,4,1],[0.0,2,9]])
B.sort(axis=1)
print(B)
x = np.array([0.0,3.7,2.2,4.5,-2.1])
I = B.searchsorted(0.0,)

print(I)
