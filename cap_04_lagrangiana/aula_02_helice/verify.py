"""Independent RK4 integration, exact-orbit checks and conserved quantities."""
import json
from pathlib import Path
import numpy as np

m,U0,b=1.,.6,7.5
kappa=2*np.pi/b
DT=1/480
OUT=Path(__file__).resolve().parent/"recursos"

def rhs(y):
    x,y,z,u,v,w=y
    c,s=np.cos(kappa*z),np.sin(kappa*z)
    return np.array([u,v,w,-U0*c/m,-U0*s/m,kappa*U0*(x*s-y*c)/m])

def rk4(y):
    k1=rhs(y); k2=rhs(y+DT*k1/2); k3=rhs(y+DT*k2/2); k4=rhs(y+DT*k3)
    return y+DT*(k1+2*k2+2*k3+k4)/6

def invariants(y):
    x,y,z,u,v,w=y
    E=m*(u*u+v*v+w*w)/2+U0*(x*np.cos(kappa*z)+y*np.sin(kappa*z))
    return np.array([E,m*(x*v-y*u+w/kappa)])

def main():
    OUT.mkdir(exist_ok=True); results={}
    for label,v0 in {"exact":.60,"perturbed":.64}.items():
        y=np.array([.6,0,0,0,v0,1/kappa]); initial=invariants(y); rows=[]
        for i in range(round(120/DT)+1):
            if i%8==0:
                rows.append([i*DT,*y,*(invariants(y)-initial)])
            y=rk4(y)
        data=np.array(rows); drift=np.max(np.abs(data[:,-2:]),axis=0)
        assert np.all(drift < 1e-11),drift
        rho=np.hypot(data[:,1],data[:,2])
        if label=="exact":
            assert np.max(np.abs(rho-.6))<1e-9
            assert np.max(np.abs(data[:,3]-data[:,0]/kappa))<1e-9
        np.savetxt(OUT/(label+"_12s.csv"),data[:721],delimiter=",",header="t_s,x_m,y_m,z_m,vx_m_s,vy_m_s,vz_m_s,energy_error_J,Lambda_error_kg_m2_s",comments="")
        results[label]={"max_sampled_energy_error_J_120s":float(drift[0]),"max_sampled_screw_momentum_error_kg_m2_s_120s":float(drift[1]),"rho_at_6s_m":float(rho[360]),"z_at_6s_m":float(data[360,3]),"max_radial_deviation_from_initial_m":float(np.max(np.abs(rho-.6)))}
    results["status"]="PASS"
    (OUT/"verification.json").write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(results,indent=2))

if __name__=="__main__": main()
