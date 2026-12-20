import matplotlib.pyplot as plt

N=10000
graine=42

print("    LCG    ")
import lcg


print("    INVERSION    ")
from inversion import simuler_binomiale, simuler_exponentielle
ech, theo, emp, fig = simuler_binomiale(16,0.53,N,graine)
fig.savefig("binomiale_inversion.png")
print("Binomiale : ésperance théorique", theo["esperance"],"empirique =",emp["esperance"])
print("Binomiale : variance théorique ", theo["variance"], "empirique = ", emp["variance"])

ech, theo, emp, fig = simuler_exponentielle(5.5,N,graine)
fig.savefig("exponentielle_inversion.png")
print("Exponentielle : ésperance théorique", theo["esperance"],"empirique =",emp["esperance"])
print("Exponentielle : variance théorique ", theo["variance"], "empirique = ", emp["variance"])

print("    TCL    ")
from tcl import simuler_normale_tcl_LGC
ech, theo, emp, fig = simuler_normale_tcl_LGC(graine,8,49,N,100)
fig.savefig("tcl.png")
print("TCL : moyenne théorique", theo["moyenne"],"empirique =",emp["moyenne"])
print("TCL : variance théorique", theo["variance"],"empirique =",emp["variance"])

print("        BOX-MULLER       ")
plt.figure()
import muller

plt.show()