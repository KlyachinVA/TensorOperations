import numpy as np
from triangulation import Triangulation

class Rectangle(Triangulation):

    def __init__(self,a,b,c,d,n,m):
        P = np.zeros(((n+1)*(m+1),2),dtype=float)
        for i in range(m+1):
            for j in range(n+1):
                x = a + j*(b-a)/n
                y = c + i*(d-c)/m
                P[i*(n+1) + j,0]=x
                P[i * (n + 1) + j, 1] = y

        F = []
        for i in range(m):
            for j in range(n):
                k1 = i * (n + 1) + j
                k2 = k1 + 1
                k3 = k1 + n + 1
                k4 = k3 + 1
                F.append((k1, k2, k4))
                F.append((k1, k4, k3))

        super().__init__(P,F)
    def CalcS(self):
        J = np.array([[0, 1], [-1, 0]], dtype=float)
        P = self.P
        T = self.T
        Q = P[T]
        R = Q[:,1:,:] - Q[:,0,:].reshape((self.M,1,2))
        Z = (R[:,0]*(R[:,1].dot(J))).sum(axis=1)
        Z = np.abs(Z)
        return Z
    def CalcH(self):
        S = self.CalcS().reshape((self.M,1))
        T = np.array(self.T)
        T1 = T.copy()

        T1[:, 0] = T[:, 1]
        T1[:, 1] = T[:, 2]
        T1[:, 2] = T[:, 0]
        T2 = np.roll(T, 1, axis=1)

        R = self.P[T2] - self.P[T1]

        A = np.sqrt((R*R).sum(axis=2))
        return S/A

    def Grad(self):
        # S = self.CalcS().reshape((self.M, 1))
        J = np.array([[0, 1], [-1, 0]], dtype=float)
        P = self.P
        T = self.T
        Q = P[T]
        dR = Q[:, 1:, :] - Q[:, 0, :].reshape((self.M, 1, 2))
        S = (dR[:, 0] * (dR[:, 1].dot(J))).sum(axis=1)
        S = np.abs(S)
        S = S.reshape((self.M, 1))
        T = np.array(self.T)
        # T1 = T.copy()

        # T1[:,0] = T[:,1]
        # T1[:, 1] = T[:, 2]
        # T1[:, 2] = T[:, 0]
        T1 = np.roll(T, 2, axis=1)
        T2 = np.roll(T,1,axis=1)

        R = self.P[T2] - self.P[T1]
        A = np.sqrt((R * R).sum(axis=2))
        H = (S/A).reshape((self.M,3,1))
        # J = np.array([[0,1],[-1,0]],dtype=float)
        V = R.dot(J)
        # N = V.shape[0]
        L = (V*V).sum(axis=2).reshape((self.M,3,1))
        V = V/np.sqrt(L)
        V = V/H
        self.grad = V
        return V
    def centers(self):
        Q = self.P[self.T]
        Q = Q.sum(axis=1)/3
        return Q
    def CalcGrad(self,f):
        u = f(self.P)
        # print(u.shape)
        M = self.M
        U = u[self.T].reshape((M,3,1))
        # print(U.shape)
        return (U*self.grad).sum(axis=1)



