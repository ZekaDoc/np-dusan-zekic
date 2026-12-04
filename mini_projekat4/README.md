# Mini projekat 4: optimizacija i skaliranje

## 1. Problem
Funkcija `sum_dist_python` za svaku od N tačaka u 2D prostoru računa zbir euklidskih rastojanja do svih ostalih tačaka. Složenost je O(N²), a implementirana je u čistom Pythonu sa dvije ugniježdene petlje (`funkcije.py`).

## 2. Profilisanje
Alat: `cProfile` (`profilisanje.py`, N = 1500). Izlaz je u `results/profil.txt`.

```
1503 function calls in 0.554 seconds
ncalls  tottime  percall  cumtime  percall  filename:lineno(function)
     1    0.554    0.554    0.554    0.554  funkcije.py:4(sum_dist_python)
  1500    0.000    0.000    0.000    0.000  {method 'append' of 'list' objects}
```

**Usko grlo:** cijelih 0.554 s (`tottime` = `cumtime`) troši se unutar same funkcije, tj. u dvostrukoj petlji koju izvršava Python interpreter. Pozivi `append` i `len` su zanemarljivi.

## 3. Ubrzanje (N = 3000)
Skripta: `benchmark.py`. Rezultati su u `results/ubrzanje.csv`.

| Verzija | Vrijeme (s) | Ubrzanje |
|---|---|---|
| Python (petlje) | 2.0605 | 1x |
| NumPy (vektorizacija po blokovima) | 0.1916 | 10.8x |
| Numba (`@njit`) | 0.0119 | 173.8x |

Rezultat je isti u sve tri verzije (provjera pomoću `np.allclose`). Numba je mjerena nakon warm-up poziva, pa vrijeme ne uključuje kompajliranje.

![Ubrzanje](results/ubrzanje.png)

## 4. Skaliranje pomoću Daska (N = 40000)
Skripta: `dask_skaliranje.py`. Podaci se dijele na chunkove (`dask.array`), a nad svakim se izvršava Numba kernel. Rezultati su u `results/dask.csv`.

| Verzija | Vrijeme (s) | Ubrzanje vs 1 jezgro |
|---|---|---|
| Numba, 1 jezgro | 2.273 | 1.00x |
| Dask, 1 worker | 3.279 | 0.69x |
| Dask, 2 workera | 1.823 | 1.25x |
| Dask, 4 workera | 1.448 | 1.57x |

![Dask](results/dask.png)

## 5. Zaključak
- Usko grlo je dvostruka petlja u čistom Pythonu.
- NumPy vektorizacija daje ubrzanje od 10.8x, a Numba 173.8x, uz isti rezultat. Time je ispunjen zahtjev od najmanje 5x.
- Dask sa 4 workera ubrzava Numba rješenje 1.57x. Ubrzanje je manje od idealnog jer Dask dodaje overhead: pokretanje procesa, kopiranje podataka workerima i kompajliranje Numba funkcije u svakom workeru. Sa jednim workerom je zato sporiji (0.69x).
- Dask se isplati kad podaci ili račun prerastu jedno jezgro ili dostupan RAM. Za ovaj problem, koji staje u memoriju, najveći dobitak daje sama Numba.

## 6. Pokretanje
```
pip install -r requirements.txt
python profilisanje.py
python benchmark.py
python dask_skaliranje.py
```

## 7. Upotrijebljeni upiti (AI)
Korišćen je Perplexity AI asistent. Upiti:
1. "kako se radi ovaj domaci" (plan rada na zadatku)
2. Upit sa rezultatima mjerenja (popunjavanje tabela i zaključka)

AI je korišćen za generisanje koda i teksta. Pokretanje, mjerenja i provjeru rezultata uradio sam sam.
