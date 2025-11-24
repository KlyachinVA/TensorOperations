import numpy as np

from triangulation import Triangulation

import time
class PolySurface(Triangulation):

    def __init__(self,P,T):
        super().__init__(P,T)

    @staticmethod
    def FromRadiusVector(R,a,b,c,d,n,m,closed=False):
        Bnd = []

        Q = np.array([[(a + i*(b-a) / n, c+ j*(d-c) / m) for i in range(n + 1)] for j in range(m + 1)])
        if closed:
            for i in range(0, m+1):
                Bnd.append(i * (n + 1))
                Bnd.append((i + 1) * (n + 1) - 1)
        else:
            for j in range(n+1):
                Bnd.append(j)
                Bnd.append(m*(n+1) + j)
            for i in range(1,m):
                Bnd.append(i*(n+1))
                Bnd.append((i+1)*(n+1) - 1)

        Q1 = Q.reshape(((n + 1)*(m+1), 2))
        P = R(Q1.T[0], Q1.T[1]).T

        T = []

        for i in range(m):
            for j in range(n):
                k1 = i * (n + 1) + j
                k2 = k1 + 1
                k3 = k1 + n + 1
                k4 = k3 + 1
                T.append((k1, k2, k4))
                T.append((k1, k4, k3))
        if closed:
            for j in range(n):
                k1 = m * (n + 1) + j
                k2 = k1 + 1
                k3 = j
                k4 = k3 + 1
                T.append((k1, k2, k4))
                T.append((k1, k4, k3))
        ps = PolySurface(P,T)
        ps.SetBoundary(Bnd)
        return ps

    def SetBoundary(self,Bnd):
        self.boundary = Bnd

    def CalcMatrices(self):
        AE = {}

        for k,tr in enumerate(self.T):
            l = k + 1

            k1,k2,k3 = tr

            if (k1,k2) in AE or (k2,k1) in AE:
                if k1 < k2:
                    AE[(k1,k2)][1] = l
                    AE[(k1,k2)][7] = 1
                else:
                    AE[(k2, k1)][1] = l
                    AE[(k2, k1)][7] = 1
            else:
                if k1 < k2:
                    AE[(k1,k2)] = [l,0,0,0,1,0,0,0]
                else:
                    AE[(k2, k1)] = [l, 0, 0, 0, 1, 0, 0, 0]

            if (k2,k3) in AE or (k3,k2) in AE:
                if k2 < k3:
                    AE[(k2,k3)][1] = l
                    AE[(k2,k3)][5] = 1
                else:
                    AE[(k3, k2)][1] = l
                    AE[(k3, k2)][5] = 1
            else:
                if k2 < k3:
                    AE[(k2,k3)] = [l,0,1,0,0,0,0,0]
                else:
                    AE[(k3, k2)] = [l, 0, 1, 0, 0, 0, 0, 0]


            if (k1,k3) in AE or (k3,k1) in AE:
                if k1 < k3:
                    AE[(k1,k3)][1] = l
                    AE[(k1,k3)][6] = 1
                else:
                    AE[(k3, k1)][1] = l
                    AE[(k3, k1)][6] = 1
            else:
                if k1 < k3:
                    AE[(k1,k3)] = [l,0,0,1,0,0,0,0]
                else:
                    AE[(k3, k1)] = [l, 0, 0, 1, 0, 0, 0, 0]

        K = len(AE)
        AI = np.zeros((K,10),dtype=int)
        I = np.zeros((self.N,K),dtype=int)
        i = 0
        for k in AE:
            AI[i,:2] = k
            AI[i,2:] = AE[k]
            I[AI[i,0],i] = 1
            I[AI[i,1],i] = 1
            i += 1
        AI[:,2:4] -= 1
        self.AI = AI
        self.I = I


    def CalcNormals(self):
        P = self.P
        T = self.T
        M = self.M
        J = np.array([[[0, 0, 0], [0, 0, -1], [0, 1, 0]],
                      [[0, 0, 1], [0, 0, 0], [-1, 0, 0]],
                      [[0, -1, 0], [1, 0, 0], [0, 0, 0]]])
        Q = P[T]
        R = Q[:, 1:, :] - Q[:, 0, :].reshape((M, 1, 3))
        # U = R[:, 1].dot(J.dot(R[:, 0].T))
        # V = np.diagonal(U, axis1=0, axis2=2).T
        # V = ((R[:,1]*J).sum(axis=2)*R[:,0]).sum(axis=1)

        A = R[:,1].reshape((M,1,3,1))
        B = R[:,0].reshape((M,3,1))
        J1 = J.reshape((1,3,3,3))
        V = (A*J1).sum(axis=2)
        V = V.reshape((M,3,3))
        V = (B*V).sum(axis=1)

        # A = R[:,1]
        # B = R[:,0]
        # V = np.cross(A,B)


        L = (V * V).sum(axis=1).reshape((M, 1))
        L = np.sqrt(L)
        Vn = V / L
        self.normals = Vn

    def CalcOrthos(self):
        self.CalcNormals()
        T = self.T
        P = self.P
        Nm = self.normals
        T1 = np.roll(T, 2, axis=1)
        T2 = np.roll(T, 1, axis=1)
        R = P[T2] - P[T1]
        V = R.copy()
        V[:, 0] = np.cross(R[:, 0], Nm)
        V[:, 1] = np.cross(R[:, 1], Nm)
        V[:, 2] = np.cross(R[:, 2], Nm)
        self.V = V
        return V
    def AreaGradient(self):
        P = self.P
        beg = time.time()
        V = self.CalcOrthos()
        end = time.time()
        # print(f"Время вычисления нормалей к ребрам -- {end - beg} сек")
        # self.CalcMatrices()
        beg = time.time()
        Z = self.AI[:,2:4]

        K = Z.shape[0]
        S1 = self.AI[:,4:7].reshape((K,3,1))
        S2 = self.AI[:,7:10].reshape((K,3,1))
        W = V[Z]
        W1 = W[:,0]
        W2 = W[:,1]
        # enum=8

        WH1 = (W1 * S1).sum(axis=1)
        WH2 = (W2 * S2).sum(axis=1)
        WH = -(WH1 + WH2)
        # print(W2[enum])
        # print(S2[enum])
        # print(WH2[enum])
        end = time.time()
        # print(f"Время подготовки к окончательному вычислению {end - beg}  сек")
        beg = time.time()
        G = self.I.dot(WH)
        # print(G)
        end = time.time()
        # print(f"Время вычисления I*WH -- {end - beg} сек")
        G[self.boundary] = 0
        # print(G)
        return G

    def save_obj(self, fname):
        file = open(fname, "w")

        for p in self.P:
            file.write("v " + str(p[0]) + " " + str(p[2]) + " " + str(p[1]) + "\n")
        file.write("\n\n")
        for face in self.T:
            file.write("f " + str(face[0] + 1) + " " + str(face[1] + 1) + " " + str(face[2] + 1) + "\n")
        file.close()


    def Area(self):

        Q = self.P[self.T]
        R = Q[:, 1:, :] - Q[:, 0, :].reshape((self.M, 1, 3))
        S =  np.cross(R[:, 0] , R[:, 1])
        return 0.5*np.sqrt((S*S).sum(axis=1)).sum()



