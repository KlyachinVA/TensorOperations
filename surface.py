import numpy as np
def f(u,v):
    return u

def g(u,v):
    return v

def h(u,v):
    return u*u - v*v

def R(u,v):
    return np.array([f(u,v),g(u,v),h(u,v)])


N = 3
u = np.array([i/N for i in range(N+1)])
v = np.array([i/N for i in range(N+1)])

U,V = np.meshgrid(u,v)
# print(U)
# print(V)
# H = R(U,V)
# print("H =",H)

Q = np.array([[(i/N,j/N) for i in range(N+1)] for j in range(N+1)])
Q1 = Q.reshape(((N+1)**2,2))
P = R(Q1.T[0],Q1.T[1]).T
print(f"Q1={Q1}")
# S = R(P)
# P = P.swapaxes(0,1)
# P = P.swapaxes(1,2)
print("P =",P)
i = 1
j = 2
print(P[i*(N+1) + j])
u,v = Q[i,j]
print(f(u,v),g(u,v),h(u,v))

F = []
for i in range(N):
    for j in range(N):
        k1 = i*(N+1) + j
        k2 = k1 + 1
        k3 = k1 + N + 1
        k4 = k3 + 1
        F.append((k1,k2,k4))
        F.append((k4,k1,k3))
print(F)