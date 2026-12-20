import time
import matplotlib.pyplot as plt
import numpy as np
from lcg import LCG

def simuler_normale_tcl_LGC(seed, mu, var, echantillon, somme):
    t_debut = time.perf_counter()

    #loi uniforme U(0, 1)
    mu_t = 0.5
    var_t = 1.0 / 12
    sigma_t = np.sqrt(var_t)

    mod = 1000000000

    X = np.empty((echantillon, somme), dtype = float)

    for i in range(echantillon):
        for j in range(somme):
            seed = LCG(seed, 123461, 13, mod)
            X[i, j] = seed / mod
    Sn = np.sum(X, axis = 1)

    Zn = (Sn - somme * mu_t) / (sigma_t * np.sqrt(somme))

    sigma = np.sqrt(var)
    tableau = mu + sigma * Zn

    temps_execution = time.perf_counter() - t_debut
    
    stats_reelles = {
        "moyenne" : float(np.mean(tableau)),
        "variance" : float(np.var(tableau, ddof = 1)),
        "ecart_type" : float(np.std(tableau, ddof = 1)),
        "temps_execution_s" : temps_execution,
    }

    stats_theoriques = {
        "moyenne" : mu,
        "variance" : var,
        "ecart_type" : sigma
    }

    graphique, axes = plt.subplots(figsize = (10, 5))

    axes.hist(
        tableau,
        bins = 50,
        density = True,
        alpha = 0.6,
        color = "black",
        edgecolor = "white",
        label = f"TCL empirique (N = {echantillon}, n = {somme})",
    )

    x_grid = np.linspace(
        mu - 4 * sigma, mu + 4 * sigma, 300
    )

    pdf_t = (
        1.0 / (sigma * np.sqrt(2.0 * np.pi))) * np.exp(-0.5 * ((x_grid - mu) / sigma) ** 2
    )

    axes.plot(
        x_grid,
        pdf_t,
        color = "red",
        lw = 2,
        label = f"densite theorique N({mu}, {var})"
    )

    axes.set_title(
        f"Simulation d'une loi normale par le TCL avec LGC\n"
        f"mu = {stats_reelles['moyenne']}, "
        f"variance = {stats_reelles['variance']}\n"
    )
    axes.legend()
    axes.set_ylabel("densité")
    axes.set_xlabel("x")
    axes.grid(alpha = 0.25)
    
    plt.tight_layout()

    return tableau, stats_theoriques, stats_reelles, graphique


def simuler_normale_tcl_loi_python(seed, mu, var, echantillon, somme):
    t_debut = time.perf_counter()
    rng = np.random.default_rng(seed)

    #loi uniforme U(0, 1)
    mu_t = 0.5
    var_t = 1.0 / 12
    sigma_t = np.sqrt(var_t)

    X = rng.uniform(0.0, 1.0, size = (echantillon, somme))
    Sn = np.sum(X, axis = 1)

    Zn = (Sn - somme * mu_t) / (sigma_t * np.sqrt(somme))

    sigma = np.sqrt(var)
    tableau = mu + sigma * Zn

    temps_execution = time.perf_counter() - t_debut
    
    stats_reelles = {
        "moyenne" : float(np.mean(tableau)),
        "variance" : float(np.var(tableau, ddof = 1)),
        "ecart_type" : float(np.std(tableau, ddof = 1)),
        "temps_execution_s" : temps_execution,
    }

    stats_theoriques = {
        "moyenne" : mu,
        "variance" : var,
        "ecart_type" : sigma
    }

    graphique, axes = plt.subplots(figsize = (10, 5))

    axes.hist(
        tableau,
        bins = 50,
        density = True,
        alpha = 0.6,
        color = "black",
        edgecolor = "white",
        label = f"TCL empirique (N = {echantillon}, n = {somme})",
    )

    x_grid = np.linspace(
        mu - 4 * sigma, mu + 4 * sigma, 300
    )

    pdf_t = (
        1.0 / (sigma * np.sqrt(2.0 * np.pi))) * np.exp(-0.5 * ((x_grid - mu) / sigma) ** 2
    )

    axes.plot(
        x_grid,
        pdf_t,
        color = "red",
        lw = 2,
        label = f"densite theorique N({mu}, {var})"
    )

    axes.set_title(
        f"Simulation d'une loi normale par le TCL avec une loi uniforme de python\n"
        f"mu = {stats_reelles['moyenne']}, "
        f"variance = {stats_reelles['variance']}\n"
    )
    axes.legend()
    axes.set_ylabel("densité")
    axes.set_xlabel("x")
    axes.grid(alpha = 0.25)
    
    plt.tight_layout()

    return tableau, stats_theoriques, stats_reelles, graphique


if __name__ == "__main__":
    seed = 42
    mu = 8
    var = 49
    echantillon = 10000
    somme = 100

    tableau, stats_theo, stats_reel, graphique = simuler_normale_tcl_LGC(
        seed=seed,
        mu=mu,
        var=var,
        echantillon=echantillon,
        somme=somme,
    )

    print("=== Statistiques théoriques ===")
    for cle, val in stats_theo.items():
        print(f"  {cle} : {val}")

    print("\n=== Statistiques réelles ===")
    for cle, val in stats_reel.items():
        print(f"  {cle} : {val}")

    plt.show()
    tableau, stats_theo, stats_reel, graphique = simuler_normale_tcl_loi_python(
        seed=seed,
        mu=mu,
        var=var,
        echantillon=echantillon,
        somme=somme,
    )
    
    print("=== Statistiques théoriques ===")
    for cle, val in stats_theo.items():
        print(f"  {cle} : {val}")
    
    print("\n=== Statistiques réelles ===")
    for cle, val in stats_reel.items():
        print(f"  {cle} : {val}")
    
    plt.show()