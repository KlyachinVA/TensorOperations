import numpy as np
import time
import math
def f(u,v):
    return u
    # a = 1.0
    # r = a*np.cosh(u/a)
    # return r*np.cos(v)

    # return np.cos(v)

def g(u,v):
    return v
    # a = 1.0
    # r = a * np.cosh(u / a)
    # return r*np.sin(v)

def h(u,v):
    # eps = 0.0
    # return eps*(u+1)*(v+1)*(1-u)*(1-v) + np.log(np.cos(u)/np.cos(v))
    # return u
    return np.arctan2(v,u)

def R(u,v):
    return np.array([f(u,v),g(u,v),h(u,v)])