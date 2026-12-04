import numpy as np
from numba import njit

def sum_dist_python(p):
    n = len(p); out = []
    for i in range(n):
        s = 0.0
        for j in range(n):
            s += ((p[i][0]-p[j][0])**2 + (p[i][1]-p[j][1])**2) ** 0.5
        out.append(s)
    return out

def sum_dist_numpy(p, block=1000):
    out = np.empty(len(p))
    for a in range(0, len(p), block):
        b = p[a:a+block]
        diff = b[:, None, :] - p[None, :, :]
        out[a:a+block] = np.sqrt((diff**2).sum(-1)).sum(1)
    return out

@njit(cache=True)
def sum_dist_numba(p):
    n = len(p); out = np.zeros(n)
    for i in range(n):
        s = 0.0
        for j in range(n):
            s += np.sqrt((p[i,0]-p[j,0])**2 + (p[i,1]-p[j,1])**2)
        out[i] = s
    return out
