import os
os.makedirs("results", exist_ok=True)
import time, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
import dask.array as da
from dask.distributed import Client
from funkcije import sum_dist_numba

def blok(chunk, full):
    return sum_dist_numba_blok(chunk, full)

from numba import njit
@njit(cache=True)
def sum_dist_numba_blok(chunk, full):
    out = np.zeros(len(chunk))
    for i in range(len(chunk)):
        s = 0.0
        for j in range(len(full)):
            s += np.sqrt((chunk[i,0]-full[j,0])**2 + (chunk[i,1]-full[j,1])**2)
        out[i] = s
    return out

if __name__ == "__main__":
    N = 40000
    full = np.random.default_rng(0).random((N, 2))
    rows = []
    t0 = time.perf_counter(); ref = sum_dist_numba(full); t_single = time.perf_counter()-t0
    rows.append(("Numba, 1 jezgro", 1, t_single))
    for w in (1, 2, 4):
        with Client(n_workers=w, threads_per_worker=1) as c:
            x = da.from_array(full, chunks=(N // (w*4), 2))
            t0 = time.perf_counter()
            res = x.map_blocks(blok, full, drop_axis=1, dtype=float).compute()
            rows.append((f"Dask, {w} worker(a)", w, time.perf_counter()-t0))
    assert np.allclose(res, ref)
    df = pd.DataFrame(rows, columns=["verzija", "workeri", "vrijeme_s"])
    df["ubrzanje_vs_1jezgro"] = t_single / df.vrijeme_s
    df.to_csv("results/dask.csv", index=False); print(df)
    ax = df.plot.bar(x="verzija", y="vrijeme_s", legend=False); ax.set_ylabel("s")
    plt.tight_layout(); plt.savefig("results/dask.png", dpi=150)
