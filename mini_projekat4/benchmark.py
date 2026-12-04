import os
os.makedirs("results", exist_ok=True)
import time, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from funkcije import *

def t(f, *a, r=3):
    best = 1e9
    for _ in range(r):
        s = time.perf_counter(); res = f(*a); best = min(best, time.perf_counter()-s)
    return best, res

N = 3000
arr = np.random.default_rng(0).random((N, 2)); lst = arr.tolist()
sum_dist_numba(arr)  # warm-up (kompajliranje)
tp, rp = t(sum_dist_python, lst, r=1)
tn, rn = t(sum_dist_numpy, arr)
tb, rb = t(sum_dist_numba, arr)
assert np.allclose(rp, rn) and np.allclose(rp, rb)
df = pd.DataFrame({"verzija": ["Python", "NumPy", "Numba"], "vrijeme_s": [tp, tn, tb]})
df["ubrzanje"] = tp / df.vrijeme_s
df.to_csv("results/ubrzanje.csv", index=False); print(df)
ax = df.plot.bar(x="verzija", y="ubrzanje", legend=False, logy=True)
ax.set_ylabel("Ubrzanje (x, log skala)"); plt.title(f"Ubrzanje, N={N}"); plt.tight_layout()
plt.savefig("results/ubrzanje.png", dpi=150)
