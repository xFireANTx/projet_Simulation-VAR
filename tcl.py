import time
import matplotlib.pyplot as plt
import numpy as np

def simuler_normale_tcl(seed, mu, var, echantillon, somme):
    t_debut = time.perf_counter()
    rng = np.random.default_rng(seed)

    #loi uniforme U(0, 1)
    mu_x = 0.5
    var_x = 1.0 / 12
    sigma_x = np.sqrt(var_x)
    X = rng.uniform(0.0, 1.0, size=(echantillon, somme))
    Sn = np.sum(X, axis = 1)
    Zn = (Sn - somme * mu) / (sigma_x * np.sqrt(somme))
    sigma = np.sqrt(var)
    echantillon = mu + sigma * Zn
    temps_execution = time.perf_counter() - t_debut
    moyenne = np.mean(echantillon)
    varience = np.var(echantillon, ddof = 1)
    ecart_type = np.std(echantillon, ddof = 1)