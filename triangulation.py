import numpy as np
from graph import Graph


class Triangulation:

    def __init__(self,P,T):
        self.P = P
        self.T = T
        self.N = len(P)
        self.n = len(P[0])
        self.M = len(T)

    def createNT(self):
        NT = [[] for p in range(0, len(self.P))]

        for i in range(0, len(self.T)):

            for k in self.T[i]:
                NT[k].append(i)
        self.NT = NT
    def find_boundary(self):
        self.createNT()
        temp = []
        bound = []
        k1 = 0
        k2 = 0
        for i in range(len(self.P)):
            temp = self.NT[i]
            k1 = len(self.NT[i])

            a = set()
            for j in range(len(temp)):

                for k in self.T[temp[j]]:
                    if k != i: a.add(k)
            k2 = len(a)
            if (k2 - k1 > 0):
                bound.append(i)

        return bound

    def create_graph(self):
        V = [i for i in range(len(self.T))]
        E = []
        S = {}

        for k,tr in enumerate(self.T):
            tr.sort()
            for i in range(len(tr)):
                e1 = tr[:i]
                e2 = tr[i+1:]
                e = tuple(e1 + e2)
                if e in S:
                    S[e].append(k)
                else:
                    S[e] = [k]


            for e in S:
                if len(S[e]) == 2:
                    E.append(S[e])

        gr = Graph(V,E)
        return gr


