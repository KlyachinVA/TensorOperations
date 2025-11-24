import numpy as np

P = np.array([[0,0,0],[1.0,0,0],[1.0,1.0,0],[0,1,0],[0.25,0.5,1.0],[0.75,0.5,1.0]])
T = np.array([[0,1,5],[0,5,4],[1,2,5],[2,4,5],[2,3,4],[3,0,4]])


def createNT(v, f):
    NT = [[] for p in range(0, len(v))]
    for i in range(0, len(f)):

        for k in f[i]:
            NT[k].append(i)
    return NT

def find_boundary(P,T):
    NT = createNT(P,T)
    temp = []
    bound = []
    kol1 = 0
    kol2 = 0
    for i in range(len(P)):
        temp = NT[i]
        kol1 = len(NT[i])
        # print temp
        a = set()
        for j in range(len(temp)):
            # if (i in faces[temp[j]]):
            for k in T[temp[j]]:
                if k != i: a.add(k)
        kol2 = len(a)
        if (kol2 - kol1 > 0):
            bound.append(i)


    return bound


if __name__ == "__main__":
    bnd = find_boundary(P,T)
    print(bnd)