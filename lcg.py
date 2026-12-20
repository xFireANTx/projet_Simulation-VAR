import time
import matplotlib.pyplot as plt
import numpy as np
import math

def LCG(seed, mult, inc, mod): 
	return (mult*seed + inc)%mod

#On cherche le plus petit diviseur premier du nombre et on l'ajoute à son tableau, on continue tant qu'il y en a. Cela nous servira pour trouver les facteur premiers du module
def liste_premier(nombre,tableau):
	if nombre < 2:
		return tableau
		
	limite = int(math.sqrt(nombre))+1 #On ne peut pas trouver de diviseur premier > sqrt(nombre)
	for i in range(2,limite):
		if(nombre%i == 0):
			tableau.append(i)
			return liste_premier(nombre//i,tableau) #On trouve récursivement les nombres premiers restants
	tableau.append(nombre)
	return tableau
	
def copremier(c,mod):
	if(math.gcd(c,mod) == 1):
		return True
	return False

#On cherche à savoir si tous les facteurs premiers du module divisent multiplicateur-1
def facteur_mod_division(module, multiplicateur):
	if(multiplicateur <= 1):
		return False
	mult = multiplicateur-1
	mod = []
	mod = liste_premier(module, mod)
	
	plus_grand_diviseur = max(mod)
	if(mult < plus_grand_diviseur):
		return False
	
	for i in mod:
		if( mult%i != 0):
			return False
	return True
	
def verif_4(module,multi):
	
	if(module%4 == 0):
		if( (multi-1)%4 != 0):
			return False
	return True
	
#on génère des paramètres qui vérifient le théorème d'Hull_Dobell à partir d'un module obtenu en fonction du temps (time.time())
def generateur_Hull_Dobel(module,multi,incrément):

	#On cherche un incrément fonctionnel si celui donné n'est pas bon
	if(incrément >= module or incrément <= 0 or not copremier(incrément,module)):
		incrément = 1
		while(math.gcd(incrément, module) != 1):
			incrément += 1
		
	if(multi <= 0 or multi >= module):
		multi = 1
	
	for k in range(module):
		if(verif_4(module,multi) and facteur_mod_division(module,multi)):
			print(f"Voici les 2 paramètres permettant d'obtenir un LCG fonctionnel à partir d'un module de :{module}\nMultiplicateur = {multi}\nIncrément = {incrément}")
			return (module,multi,incrément)
		multi = (multi % (module -1))+1
	return (module,1,incrément)
	
	

nb_génération = 10000 #Combien de fois on utilise le générateur de nombres (l'échantillon)

################# MAUVAIS GENERATEUR ########################

module_mauvais = 40
multi_mauvais = 1
incrément_mauvais = 4
x_0_mauvais = 13
x_n_mauvais = 13

tableau_mauvais = [0] * module_mauvais

for k in range(nb_génération):
	x_n_mauvais = LCG(x_n_mauvais, multi_mauvais, incrément_mauvais, module_mauvais)
	tableau_mauvais[x_n_mauvais] += 1

valeurs = list(range(module_mauvais))
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(valeurs, tableau_mauvais, width=0.7, color="blue", edgecolor="black")
ax.set_xticks(valeurs)
ax.set_xlabel("Valeur générée")
ax.set_ylabel("Effectif (fréquence)")
ax.set_title("Répartition des valeurs d'un LCG mauvais")
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
#plt.show()
plt.savefig("Mauvais_générateur.png", dpi=300, bbox_inches='tight')
plt.close()
################# BON GENERATEUR ############################

seed_max = 20
tableau_bon = [0] * seed_max


multi = 21
incrément = 13
module = seed_max
x_0 = 13 
x_n = x_0

valeur_lcg = generateur_Hull_Dobel(module,multi,incrément)
_, multi, incrément = valeur_lcg


for k in range(nb_génération):
	x_n = LCG(x_n, multi, incrément, module)
	tableau_bon[x_n]+=1

valeurs = list(range(module))
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(valeurs, tableau_bon, width=0.7, color="blue", edgecolor="black")
ax.set_xticks(valeurs)
ax.set_xlabel("Valeur générée")
ax.set_ylabel("Effectif (fréquence)")
ax.set_title("Répartition des valeurs d'un LCG Bon")
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("Bon_générateur.png", dpi=300, bbox_inches='tight')
#plt.show()
plt.close()

module = 1000000000
multi = 123461
tableau_uni = []
for k in range(nb_génération):
	x_n = LCG(x_n, multi, incrément, module)
	tableau_uni.append(x_n/module)

print(tableau_uni)

# Densité théorique de U(0, 1) : f(x) = 1 sur [0, 1], 0 ailleurs
x_theo = np.linspace(-0.1, 1.1, 300)
y_theo = np.where((x_theo >= 0) & (x_theo <= 1), 1.0, 0.0)

plt.hist(tableau_uni, bins=40, density=True, alpha=0.6, color='b', label='U simulé')
plt.plot(x_theo, y_theo, 'r-', linewidth=2, label='Densité théorique U(0, 1)')
plt.title("Distribution de U ~ U(0, 1)")
plt.xlabel("Valeur")
plt.ylabel("Densité")
plt.legend()
#plt.show()
plt.savefig("Loi_uniforme(0,1).png", dpi=300, bbox_inches='tight')
plt.close()
