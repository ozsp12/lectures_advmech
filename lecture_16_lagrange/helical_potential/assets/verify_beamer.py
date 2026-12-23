"""Independent Cartesian integration and reduced linear stability check."""
import numpy as np
from scipy.integrate import solve_ivp
m,U0,R,b=1.,.6,.6,7.5
kappa=2*np.pi/b
Omega=np.sqrt(U0/(m*R))
v=Omega/kappa
def rhs(t,s):
    x,y,z,vx,vy,vz=s
    c,sn=np.cos(kappa*z),np.sin(kappa*z)
    return [vx,vy,vz,-U0*c/m,-U0*sn/m,kappa*U0*(x*sn-y*c)/m]
def invariants(s):
    x,y,z,vx,vy,vz=s
    E=.5*m*(vx*vx+vy*vy+vz*vz)+U0*(x*np.cos(kappa*z)+y*np.sin(kappa*z))
    L=m*(x*vy-y*vx+vz/kappa)
    return E,L
print(f"kappa={kappa:.12f}  Omega={Omega:.12f}  v={v:.12f}")
t=np.linspace(0,120,12001)
for name,vy0 in [('exact',R*Omega),('perturbed',.64)]:
    y0=[R,0,0,0,vy0,v]
    sol=solve_ivp(rhs,(0,120),y0,method='DOP853',t_eval=t,rtol=1e-12,atol=1e-13,max_step=.05)
    rho=np.hypot(sol.y[0],sol.y[1])
    E,L=invariants(sol.y)
    print(f"{name}: rho(6)={rho[600]:.12f}, z(6)={sol.y[2,600]:.12f}")
    print(f"  rho range (sampled)={rho.min():.9f} .. {rho.max():.9f}")
    print(f"  max dE={abs(E-E[0]).max():.3e}, max dLambda={abs(L-L[0]).max():.3e}")
    assert abs(E-E[0]).max()<1e-9 and abs(L-L[0]).max()<1e-9
a=(kappa*R)**2
s=np.roots([1,2-a,1-3*a])
print(f"a={a:.12f}, threshold b={2*np.pi*np.sqrt(3)*R:.12f}, s roots={s}")
assert a<1/3 and (s<0).all()
# Camera handedness: right × up = vector toward observer.
yaw,elev=-.38,.43
right=np.array([np.sin(yaw),np.cos(yaw),0])
up=np.array([-np.cos(yaw)*np.sin(elev),np.sin(yaw)*np.sin(elev),np.cos(elev)])
viewer=np.array([np.cos(yaw)*np.cos(elev),-np.sin(yaw)*np.cos(elev),np.sin(elev)])
assert np.allclose(np.cross(right,up),viewer)
print("Camera: right × up = viewer; right-handed projection PASS")
