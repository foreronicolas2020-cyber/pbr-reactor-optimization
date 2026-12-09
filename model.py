import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar

def rhs(w,z,alpha=.0019,k1=100,k2=1500):
    a,b,c,d,y=z
    ft=a+b+c+d
    ca,cb,cc=.2*y*np.array([a,b,c])/ft
    r1=k1*ca*cb**2; r2=k2*ca**2*cc**3
    return [-r1-2*r2/3,-2*r1,r1-r2,r2/3,-alpha*ft/(40*y)]

def simulate(wf=1000,alpha=.0019,k1=100,k2=1500):
    def pressure_limit(w,z): return z[4]-.01
    pressure_limit.terminal=True
    pressure_limit.direction=-1
    sol=solve_ivp(lambda w,z:rhs(w,z,alpha,k1,k2),(0,wf),[10,10,0,0,1],rtol=1e-10,atol=1e-12,dense_output=True,events=pressure_limit,max_step=5)
    if not sol.success or sol.t[-1]<wf: raise ValueError('Integration failed or pressure limit reached')
    return sol

def validate(z):
    a,b,c,d,y=z
    xi=(10-b)/2
    np.testing.assert_allclose(a,10-xi-2*d,atol=1e-8)
    np.testing.assert_allclose(c,xi-3*d,atol=1e-8)
    assert np.all(z[:4]>=-1e-9) and np.all(y>0)

def optimum(sol):
    return minimize_scalar(lambda w:-sol.sol(w)[2],bounds=(0,sol.t[-1]),method='bounded').x

if __name__=='__main__':
    s=simulate(); validate(s.y); w=optimum(s)
    print('Outlet:',s.sol(1000)); print('Optimum:',w,s.sol(w))
