import numpy as np

from triangulation import Triangulation

class PolySurface(Triangulation):

    def __init__(self,P,T):
        super().__init__(P,T)

    def CalcNormals(self):
        P = self.P
        T = self.T
        M = self.M
        J = np.array([[[0, 0, 0], [0, 0, -1], [0, 1, 0]],
                      [[0, 0, 1], [0, 0, 0], [-1, 0, 0]],
                      [[0, -1, 0], [1, 0, 0], [0, 0, 0]]])
        Q = P[T]
        R = Q[:, 1:, :] - Q[:, 0, :].reshape((M, 1, 3))
        U = R[:, 1].dot(J.dot(R[:, 0].T))
        V = np.diagonal(U, axis1=0, axis2=2).T

        L = (V2 * V2).sum(axis=1).reshape((M, 1))
        L = np.sqrt(L)
        Vn = V2 / L
        self.normals = Vn


    def AreaGradient(self):
        P = self.P
        T = self.T
