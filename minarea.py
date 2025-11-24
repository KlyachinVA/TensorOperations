
from polysurface import PolySurface
import numpy as np
import time
import math
import catenoid as ctn
import sherk
import helicoid as hel
def f(u,v):
    return u
    # a = 1.0
    # r = a*np.cosh(1/a)
    # return r*np.cos(v)

    # return np.cos(v)

def g(u,v):
    return v
    # a = 1.0
    # r = a * np.cosh(1 / a)
    # return r*np.sin(v)

def h(u,v):
    eps = 1.0
    return eps*(u+1)*(v+1)*(1-u)*(1-v) + np.log(np.cos(u)/np.cos(v))
    # return u
    # return np.arctan2(v,u) + eps*(u-1)*(2-u)*(v-1)*(2-v)

def R(u,v):
    return np.array([f(u,v),g(u,v),h(u,v)])


def calc_catenoid():
    n = 30
    m = 30
    h = 1.0
    a = -1.0*h
    b = 1.0*h
    c = -1.0#0.0#-1.0*h#0.0
    d = 1.0#2.0*np.pi*(1-1/m)

    ps = PolySurface.FromRadiusVector(R, a, b, c, d, n, m,closed=False)
    shr = PolySurface.FromRadiusVector(sherk.R,a,b,c,d,n,m,closed=False)
    ps.save_obj("surfaces-obj/cylinder.obj")
    ps.CalcMatrices()

    N = 4000
    eps = 0.05
    for k in range(N):
        print(f"Итерация {k}")
        G = ps.AreaGradient()
        ps.P -= eps*G

    ps.save_obj(f"surfaces-obj/calc-catenoid-norm-{N}.obj")

    dS = shr.Area() - ps.Area()
    print(f"{shr.Area()} - {ps.Area()}")
    err = math.fabs(dS)
    print(f"error={err}")



if __name__ == "__main__":
    calc_catenoid()