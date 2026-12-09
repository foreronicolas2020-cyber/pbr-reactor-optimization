import numpy as np
import matplotlib.pyplot as plt
from model import simulate, validate, optimum
s=simulate(); w=np.linspace(0,1000,1001); z=s.sol(w); validate(z); wo=optimum(s)
a,b,c,d,y=z
sel=np.divide(c,d,out=np.full_like(c,np.nan),where=d>0)
np.savetxt('profiles.csv',np.column_stack((w,z.T,sel)),delimiter=',',header='W_kg,FA_mol_min,FB_mol_min,FC_mol_min,FD_mol_min,P_over_P0,C_over_D',comments='')
fig,ax=plt.subplots(figsize=(9,5))
for f,l in zip(z[:4],'ABCD'): ax.plot(w,f,label=l)
ax.axvline(wo,ls='--',label='Maximum C'); ax.set(xlabel='Catalyst weight (kg)',ylabel='Molar flow (mol/min)'); ax.legend(); fig.tight_layout(); fig.savefig('profiles.png',dpi=160); plt.close(fig)
fig,ax=plt.subplots(figsize=(9,5)); ax.plot(w,y); ax.set(xlabel='Catalyst weight (kg)',ylabel='P/P0'); fig.tight_layout(); fig.savefig('pressure.png',dpi=160); plt.close(fig)
fig,ax=plt.subplots(figsize=(9,5)); ax.semilogy(w[1:],sel[1:]); ax.set(xlabel='Catalyst weight (kg)',ylabel='C/D'); fig.tight_layout(); fig.savefig('selectivity.png',dpi=160); plt.close(fig)
print('Sensitivity to reaction 2 rate constant (hypothetical)')
for factor in [.8,1,1.2]:
    t=simulate(k2=1500*factor); q=optimum(t); print(factor,q,t.sol(q)[2])
