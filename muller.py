import time
import matplotlib.pyplot as plt
import numpy as np
import math

def LCG(seed, mult, inc, mod): 
	return (mult*seed + inc)%mod


multi = 123461
incrément = 13
nb_génération = 10000
module = 1000000000
seed = 42

x = []
y = []
seed_max = 1000000000

mu = 8
sigma = 7
epsilon = 0.000000001

for k in range(nb_génération):
	
	# U et V suivent la loi uniforme U(0,1)
	seed = LCG(seed, multi, incrément, module)
	u_valeur = max(seed/module, epsilon)#On prend le maximum au cas où seed = 0 car on utilise log sur u_valeur après
	
	seed = LCG(seed, multi, incrément, module)
	v_valeur = seed/module
	
	#On applique les opérations sur les différentes valeurs U et V pour obtenir X et Y qui suivent la loi normal N(0,1)
	x_temp = math.sqrt(-2*math.log(u_valeur)) * math.cos( 2 * math.pi * v_valeur)
	y_temp = math.sqrt(-2*math.log(u_valeur)) * math.sin( 2 * math.pi * v_valeur)
	
	#On utilise le corrolaire de la transformation affine pour que X et Y suivent la loi normal N(mu = 8, sigma²= 49)
	x_temp = sigma * x_temp + mu
	y_temp = sigma * y_temp + mu
	
	x.append(x_temp)
	y.append(y_temp)	

	
#print(f"Valeur de X~N(8,49): \n {x}")

x_theo = np.linspace(mu - 4*sigma, mu + 4*sigma, 200)
y_theo = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x_theo - mu) / sigma)**2)

plt.hist(x, bins=40, density=True, alpha=0.6, color='b', label='X simulé')
plt.plot(x_theo, y_theo, 'r-', linewidth=2, label='Densité théorique N(8, 49)')
plt.title(f"Distribution de X ~ N(8, 49)\nMéthode Box-Muller\nQuantité de nombres générés: {nb_génération}")
plt.xlabel("Valeur")
plt.ylabel("Densité")
plt.legend()
#plt.show()
plt.savefig("Loi_Normal(8,49).png", dpi=300, bbox_inches='tight')
plt.close()
