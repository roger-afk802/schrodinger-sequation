import numpy as np
import matplotlib.pyplot as plt
m = 9.1093837e-31       
hbar = 1.054571817e-34  
eV = 1.602176634e-19    
L_nm = float(input("Enter well width (nm): "))     
V0_eV =float(input("Enter energy barrier(ev): ")) 
L = L_nm * 1e-9
E = np.linspace(0.01, V0_eV - 0.01,20000)
def K(E):
    return np.sqrt(2 * m * E * eV) / hbar 
def alpha(E):
    return np.sqrt(2 * m * (V0_eV - E) * eV) / hbar
def f_tan(E):
    k=K(E)
    a=alpha(E)
    return np.tan(k*L/2)
def f_cot(E):
    k=K(E)
    a=alpha(E)
    return -1/np.tan(k*L/2) 
def f_rhs(E):
    k=K(E)
    a=alpha(E)
    return a/k

ytan=f_tan(E)
ycot=f_cot(E)
yrhs=f_rhs(E)
ytan[np.abs(ytan) > 10] = np.nan 
ycot[np.abs(ycot) > 10] = np.nan

plt.plot(E, ytan, label='tan(kL/2)') 
plt.plot(E, ycot, label='-cot(kL/2)')
plt.plot(E, yrhs, label='α/k')
plt.legend()
plt.xlabel('E (eV)')
plt.xlim(0,V0_eV)
plt.ylim(-2,10)
feven=ytan-yrhs 
fodd=ycot-yrhs
roots = []
i=0
for i in range(len(E) -1):
    if feven[i]*feven[i+1]<0:
        roots.append(E[i])
    if fodd[i]*fodd[i+1]<0:
        roots.append(E[i])
roots.sort() 
roots2=[]
for i in range(len(roots)):
    if len(roots2)==0:
        roots2.append(roots[i])
    elif abs(roots[i] - roots2[-1]) > 0.1:
        roots2.append(roots[i])
for n, e in enumerate(roots2, start=1):
    plt.plot(e,f_rhs(e),"ko")#畫黑點
    plt.text(e+0.5,f_rhs(e)+0.3,f"{e:.2f} eV\nn={n}")
plt.show()
