# simulation par inversion de B(16,0.53) et exponentielle E(5.5)

import os
import numpy as np
import matplotlib.pyplot as plt
module= 10**9
multi = 123461
incrément = 13

#memes a et c que lcg mais avec un m trés grand devant N
def LCG( seed, mult, inc, mod):
    return (mult*seed + inc) % mod

# génerateur uniforme à partir de la lcg de la partie 1
def uniformes_lcg(N, graine):
    x = graine
    U = []
    for k in range(N):
        x = LCG(x,multi, incrément, module)
        U.append(x / module)
    return U

# probabilités P(X=k) pour k=0 avec la récurrence
def probas_binomiale(n,p):
    probas = [(1-p)**n]
    for k in range(n):
        suivante = probas[k]*((n-k) / (k+1))*(p / ( 1- p))
        probas.append(suivante)
    return probas


# fonction de répartition
def repartition_binomiale(probas):
    F=[]
    cumul = 0
    for proba in probas:
        cumul = cumul + proba
        F.append(cumul)
    return F

# Inverse generalise: plus petit k tel que F(k) >= u
# k < len(F) - 1 pour ne pas sortir de la liste
def inverse_binomiale(u,F):
    k = 0
    while k < len(F) - 1 and F[k] < u:
        k = k + 1
    return k

#Simulation de la loi binomiale par inversion
#entrées: n,p, taille N de l'échantillon, graine, generateur d'uniformes
# Sorties: echantillon, valeurs theoriques, valeurs empiriques, figure

def simuler_binomiale(n,p,N,graine, generateur=uniformes_lcg):
    probas = probas_binomiale(n,p)
    F = repartition_binomiale(probas)

    U= np.array( generateur(N,graine))
    echantillon=[]
    for u in U:
        echantillon.append(inverse_binomiale(u,F))
    echantillon= np.array(echantillon)

    #frequence empirique de valeurs k
    frequences = []
    for k in range(n+1):
        frequences.append(np.sum( echantillon ==k) / N)
    theorique = {"esperance": n * p, "variance":n*p*(1-p),"probas":probas}
    empirique = {"esperance": np.mean(echantillon),"variance":np.var(echantillon),"frequences":frequences}

    #diagramme en batons: theorique en bleu et empirique en orange
    valeurs = np.arange(n+1)
    fig, axe = plt.subplots(figsize=(9,5))
    axe.bar(valeurs - 0.2, probas, width=0.4, label="théorique P(X=k)")
    axe.bar(valeurs + 0.2, frequences, width=0.4, label="empirique(fréquences)")
    axe.set_xticks(valeurs)
    axe.set_xlabel("k")
    axe.set_ylabel("probabilité")
    axe.set_title(f"Binomiale B({n},{p}) simulée par inversion (N={N})")
    axe.legend()

    return echantillon, theorique, empirique, fig

#Loi exponentielle E(theta) par inversion
#Entrées: theta, taille N, graine, generateurs d'uniformes, largeur delta des classes
#Sorties: echantillon, valeurs theoriques, valeurs empiriques, figure

def simuler_exponentielle( theta,N,graine,generateur=uniformes_lcg, delta= 0.02):
    U = np.array(generateur(N,graine))
    echantillon = -np.log(1 - U) / theta
    theorique = { "esperance": 1 / theta, "variance": 1 / theta **2}
    empirique = {"esperance": np.mean(echantillon),"variance":np.var(echantillon)}

    # densité empirique : ni / ( N x Delta) sur des classes largeurs Delta
    bornes = np.arange(0, echantillon.max()+ 2 * delta, delta)
    effectifs, bornes = np.histogram(echantillon, bins=bornes)
    centres = (bornes[:-1]+ bornes[1:]) / 2
    densite_empirique = effectifs / (N * delta)

    #courbe de la densité théorique + nuage des points de la densité empirique
    x = np.linspace(0,1.2,500)
    fig, axe = plt.subplots(figsize=(9,5))
    axe.plot(x, theta * np.exp(-theta * x), label="densité théorique f(x)")
    axe.scatter(centres, densite_empirique, s=12, color="orange", label=f"densité empirique (classes de {delta})")
    axe.set_xlim(0,1.2)
    axe.set_xlabel("x")
    axe.set_ylabel("densité")
    axe.set_title(f"Exponentielle E({theta}) simulée par inversion (N= {N})")
    axe.legend()

    return echantillon, theorique, empirique, fig

if __name__ == "__main__":
    N= 10000
    graine = 42

    ech_bin, theo_bin, emp_bin, fig_bin = simuler_binomiale(16, 0.53,N, graine)
    print("=== Binomiale B(16,0.53) ===")
    print("Esperance: theorique =", round(theo_bin["esperance"], 4), "empirique =", round (emp_bin["esperance"],4))
    print("Variance: theorique =", round(theo_bin["variance"], 4), "empirique =", round (emp_bin["variance"],4))
    for k in range(17):
        print("k=", k, "P(X=K)=", round(theo_bin["probas"][k],5), "frequence =", round(emp_bin["frequences"][k],5))


    ech_exp, theo_exp, emp_exp, fig_exp = simuler_exponentielle(5.5, N, graine)
    print("=== Exponentielle E(5.5) ===")
    print("Esperance: theorique=", round(theo_exp["esperance"],5), "empirique =", round(emp_exp["esperance"],5))
    print("Variance: theorique=", round(theo_exp["variance"],5), "empirique =", round(emp_exp["variance"],5))

    dossier = os.path.dirname(os.path.abspath(__file__))
    fig_bin.savefig(os.path.join(dossier, "binomiale_inversion.png"))
    fig_exp.savefig(os.path.join(dossier, "exponentielle_inversion.png"))
    plt.show()