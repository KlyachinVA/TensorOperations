import numpy as np

P = np.array([[0,0,0.0],[1,0,0],[1,1,0],[0,1,0],
              [0,0,1.0],[1,0,1],[1,1,1],[0,1,1]])
N = len(P)
T = np.array([[0,1,3,4],[1,2,3,6],[4,6,5,1],[6,4,7,3],[1,3,4,6]])
M = len(T)
T0 = T[:,np.array([1,2,3])]
T1 = T[:,np.array([2,0,3])]
T2 = T[:,[0,1,3]]
T3 = T[:,[2,1,0]]
print(T0)
# print(T3)
Q = P[T]
# print(Q)
Q0 = P[T0]
print(f"Q0={Q0}")
Q1 = P[T1]
Q2 = P[T2]
R0 = Q0[:,1:] - Q0[:,0].reshape((M,1,3))

Z = np.cross(R0[:,0],R0[:,1])
U = (Z*R0[:,1]).sum(axis=1)
print(U)
print(Z)