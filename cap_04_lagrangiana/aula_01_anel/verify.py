"""Independent RK4 integration and analytical checks for the spring-mounted ring."""
import json
from pathlib import Path
import numpy as np

M, m, a, k, g = 2.4, .9, .95, 14., 9.81
DT = 1 / 480
OUT = Path(__file__).resolve().parent / "recursos"

def rhs(state):
    X, q, v, w = state
    s, c = np.sin(q), np.cos(q)
    # Solve the coupled Euler–Lagrange equations directly.
    mat = [[M+m, m*a*c], [m*a*c, m*a*a]]
    acc, alpha = np.linalg.solve(mat, [-2*k*X+m*a*s*w*w, -m*g*a*s])
    return np.array([v, w, acc, alpha])

def rk4(y):
    k1 = rhs(y); k2 = rhs(y + DT*k1/2)
    k3 = rhs(y + DT*k2/2); k4 = rhs(y + DT*k3)
    return y + DT*(k1+2*k2+2*k3+k4)/6

def energy(y):
    X,q,v,w = y
    return .5*(M+m)*v*v + m*a*np.cos(q)*v*w + .5*m*a*a*w*w + k*X*X - m*g*a*np.cos(q)

def run(y0, seconds=120):
    y = np.array(y0, dtype=float)
    e0 = energy(y)
    rows = []
    for i in range(round(seconds/DT)+1):
        if i % 8 == 0:
            rows.append([i*DT, *y, energy(y)-e0])
        y = rk4(y)
    return np.array(rows)

def main():
    OUT.mkdir(exist_ok=True)
    results = {}
    freq = np.sqrt(np.sort(np.roots([M*a,-((M+m)*g+2*k*a),2*k*g])))
    assert freq[0] < np.sqrt(g/a) < freq[1]
    results["normal_frequencies_rad_s"] = freq.tolist()
    for label, y0 in {"bead_displaced":[0,np.pi/3,0,0], "ring_displaced":[.45,0,0,0]}.items():
        y0 = np.array(y0); data=run(y0); drift = np.max(np.abs(data[:,-1]))
        assert drift < 2e-9, drift
        np.savetxt(OUT/(label+"_12s.csv"), data[:721], delimiter=",", header="t_s,X_m,theta_rad,V_m_s,omega_rad_s,energy_error_J", comments="")
        results[label]={"initial_accelerations":rhs(y0)[2:].tolist(),"theta_at_1s_deg":float(np.degrees(data[60,2])),"max_sampled_energy_error_J_120s":float(drift)}
    assert results["bead_displaced"]["initial_accelerations"][0] > 0
    assert abs(results["ring_displaced"]["initial_accelerations"][0]+a*results["ring_displaced"]["initial_accelerations"][1]) < 1e-12
    ratio=freq**2/(g-a*freq**2)
    for qdeg in [6,60]:
        q0=np.radians(qdeg); data=run([0,q0,0,0],12)
        t=data[:,0]
        lin=q0*(ratio[0]*np.cos(freq[0]*t)-ratio[1]*np.cos(freq[1]*t))/(ratio[0]-ratio[1])
        results[f"linear_error_{qdeg}deg_max_deg"]=float(np.max(np.abs(np.degrees(data[:,2]-lin))))
    results["status"]="PASS"
    (OUT/"verification.json").write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(results,indent=2))

if __name__=="__main__": main()
