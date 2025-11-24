from polysurface import PolySurface
import numpy as np
import time
def f(u,v):
    # return u
    return np.cosh(u)*np.cos(v)

def g(u,v):
    # return v
    return np.cosh(u)*np.sin(v)

def h(u,v):
    # return np.arctan2(v,u)
    return u #+ 2*v
    return u*u + v*v
    # eps = 0.0
    # return eps * (u + 1) * (v + 1) * (1 - u) * (1 - v) + np.log(np.cos(u) / np.cos(v))

def R(u,v):
    return np.array([f(u,v),g(u,v),h(u,v)])

def test_normals():
    a = -0.3
    b = 0.3
    c = 0.0
    d = np.pi
    n = 100
    m = 100
    n1 = (n+1)*(m+1) - 1
    n2 = n1 - n - 2
    ps = PolySurface.FromRadiusVector(R,a,b,c,d,n,m,closed=False)
    ps.CalcNormals()
    # print(ps.normals)
    beg = time.time()
    ps.CalcMatrices()
    end = time.time()
    print(f"Время вычисления матриц {end - beg} сек")
    enum = 1
    # print(ps.AI[enum])
    # V = ps.CalcOrthos()
    # #
    # V = V.sum(axis=1)
    # print(V.shape)

    beg = time.time()
    G = ps.AreaGradient()
    end = time.time()
    # print(WH.shape)
    # k = 17
    # l = ps.boundary[k]
    # print(f"Градиент в граничных точках = {G[ps.boundary]}")
    print(f"Число вершин -- {ps.N}")
    print(f"Число граней -- {ps.M}")
    print(f"Число ребер -- {ps.N + ps.M -1}")
    print(f"Время расчета градиента для {ps.M}-гранной поверхности: {end - beg} сек.")
    delta = np.abs(G).sum()
    print(f"||Grad|| = {delta}")
    # print(ps.AI)



def test_calc_boundary():
    a = -1.0
    b = 1.0
    c = -1.0
    d = 1.0  # 2.0*np.pi
    n = 3
    m = 3
    n1 = (n + 1) * (m + 1) - 1
    n2 = n1 - n - 2
    ps = PolySurface.FromRadiusVector(R, a, b, c, d, n, m, closed=True)

    bnd = ps.find_boundary()
    print(bnd)
    print(ps.boundary)


if __name__ == "__main__":
    test_normals()
    # bnd = test_calc_boundary()


