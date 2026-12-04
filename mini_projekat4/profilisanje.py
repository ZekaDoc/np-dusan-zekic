import cProfile, pstats, numpy as np
import os
os.makedirs("results", exist_ok=True)
from funkcije import sum_dist_python
p = np.random.default_rng(0).random((1500, 2)).tolist()
pr = cProfile.Profile(); pr.enable(); sum_dist_python(p); pr.disable()
st = pstats.Stats(pr).sort_stats("cumtime")
with open("results/profil.txt", "w") as f:
    st.stream = f; st.print_stats(10)
