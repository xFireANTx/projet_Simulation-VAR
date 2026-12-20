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
			return liste_premier(nombre//i,tableau)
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

	
	

nb_génération = 10000 #Combien de fois on utilise le générateur de nombres

################# MAUVAIS GENERATEUR ########################
"""
module_mauvais = 20
multi_mauvais = 1
incrément_mauvais = 4
x_0_mauvais = int(time.time())
x_n_mauvais = x_0_mauvais

tableau_mauvais = [0] * module_mauvais

for k in range(nb_génération):
	x_n_mauvais = LCG(x_n_mauvais, multi_mauvais, incrément_mauvais, module_mauvais)
	tableau_mauvais[x_n_mauvais] += 1
	
fig, ax = plt.subplots()
ax.bahr(uniques[k for k in range(nb_génération)],tableau_mauvais)
ax.set_ylabel
plt.show()"""
################# BON GENERATEUR ############################

seed_max = 10000
valeur = [0] * seed_max
x_0 = int(time.time())%seed_max
x_n = x_0

multi = 4
incrément = 13
module = seed_max

valeur_lcg = generateur_Hull_Dobel(module,multi,incrément)
multi = valeur_lcg[1]
incrément = valeur_lcg[2]


for k in range(nb_génération):
	x_n = LCG(x_n, multi, incrément, module)
	#print(x_n)
	valeur[x_n]+=1

#print(f"Tableau: \n {valeur}")


tableau_uni = []
for k in range(nb_génération):
	x_n = LCG(x_n, multi, incrément, module)
	tableau_uni.append(x_n/module)

print(f"Valeur de X~U(0,1): \n {tableau_uni}")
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
			return liste_premier(nombre//i,tableau)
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

	
	

nb_génération = 10000 #Combien de fois on utilise le générateur de nombres

################# MAUVAIS GENERATEUR ########################
"""
module_mauvais = 20
multi_mauvais = 1
incrément_mauvais = 4
x_0_mauvais = int(time.time())
x_n_mauvais = x_0_mauvais

tableau_mauvais = [0] * module_mauvais

for k in range(nb_génération):
	x_n_mauvais = LCG(x_n_mauvais, multi_mauvais, incrément_mauvais, module_mauvais)
	tableau_mauvais[x_n_mauvais] += 1
	
fig, ax = plt.subplots()
ax.bahr(uniques[k for k in range(nb_génération)],tableau_mauvais)
ax.set_ylabel
plt.show()"""
################# BON GENERATEUR ############################

seed_max = 10000
valeur = [0] * seed_max
x_0 = int(time.time())%seed_max
x_n = x_0

multi = 4
incrément = 13
module = seed_max

valeur_lcg = generateur_Hull_Dobel(module,multi,incrément)
multi = valeur_lcg[1]
incrément = valeur_lcg[2]


for k in range(nb_génération):
	x_n = LCG(x_n, multi, incrément, module)
	#print(x_n)
	valeur[x_n]+=1

#print(f"Tableau: \n {valeur}")


tableau_uni = []
for k in range(nb_génération):
	x_n = LCG(x_n, multi, incrément, module)
	tableau_uni.append(x_n/module)

print(f"Valeur de X~U(0,1): \n {tableau_uni}")
