import time
import matplotlib.pyplot as plt
import numpy as np

def simuler_normale_tcl(seed, mu, var, echantillon, somme):
    t_debut = time.perf_counter()
    rng = np.random.default_rng(seed)

    #loi uniforme U(0, 1)
    mu_t = 0.5
    var_t = 1.0 / 12
    sigma_t = np.sqrt(var_t)


    X = rng.uniform(0.0, 1.0, size=(echantillon, somme))
    Sn = np.sum(X, axis = 1)

    Zn = (Sn - somme * mu) / (sigma_t * np.sqrt(somme))

    sigma = np.sqrt(var)
    echantillon = mu + sigma * Zn

    temps_execution = time.perf_counter() - t_debut
    
    stats_reelles = {
        "moyenne" : float(np.mean(echantillon)),
        "varience" : float(np.var(echantillon, ddof = 1)),
        "ecart_type" : float(np.std(echantillon, ddof = 1)),
        "temps_execution_s" : temps_execution,
    }

    stats_theoriques = {
        "moyenne" : mu_t,
        "variance" : var_t,
        "ecart_type" : sigma_t
    }

    graphique, axes = plt.subplots(figsize = (10, 5))
    axes.hist(
        echantillon,
        bins = 50,
        density = True,
        alpha = 0.6,
        color = "black",
        edgecolor = "white",
        label = f"TCL empirique (N = {echantillon}, n = {somme})",
    )

    x_grid = np.linspace(
        mu_t - 4 * sigma_t, mu_t + 4 * sigma_t, 300
    )

    pdf_t = (
        1.0 / (sigma_t * np.sqrt(2.0 * np.pi))) * np.exp(-0.5 * ((x_grid - mu_t) / sigma_t) ** 2
    )

    axes.plot(
        x_grid,
        pdf_t,
        color = "red",
        lw = 2,
        label = f"densite theorique N({mu_t}, {var_t})"
    )

    axes.set_title("simulation d'une loie normale par le TCL")
    axes.legend()
    axes.set_ylabel("desite")
    axes.set_xlabel("x")
    axes.grid(alpha = 0.25)
    plt.tight_layout()

    return echantillon, stats_theoriques, stats_reelles, graphique


