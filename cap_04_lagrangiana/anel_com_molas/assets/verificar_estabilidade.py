"""Independent numerical checks using the mass-matrix equations."""
import numpy as np
from scipy.integrate import solve_ivp

M, m, a, k, g = 2.4, .9, .95, 14., 9.81
y0 = np.array([0., np.pi/3, 0., 0.])

def rhs(t, y):
    x, q, v, w = y
    c, s = np.cos(q), np.sin(q)
    mat = np.array([[M+m, m*a*c], [m*a*c, m*a*a]])
    force = np.array([-2*k*x + m*a*s*w*w, -m*g*a*s])
    u, z = np.linalg.solve(mat, force)
    return np.array([v, w, u, z])

def energy(y):
    x, q, v, w = y
    return .5*(M+m)*v*v + m*a*np.cos(q)*v*w + .5*m*a*a*w*w + k*x*x-m*g*a*np.cos(q)

u, z = rhs(0., y0)[2:]
print(f"Release: Xddot={u:.9f} m/s², thetaddot={z:.9f} rad/s²")
omega = np.sqrt(np.sort(np.roots([M*a, -((M+m)*g+2*k*a), 2*k*g])))
print("Frequencies:", omega)
uncoupled = np.sqrt([2*k/(M+m), g/a])
print("Without mixed term:", uncoupled)
ax = u + a*np.cos(y0[1])*z
contact = m*ax/(-np.sin(y0[1]))
print(f"Bead horizontal acceleration: {ax:.9f} m/s²")
print(f"Inward contact magnitude: {contact:.9f} N; reaction horizontal component: {contact*np.sin(y0[1]):.9f} N")
assert contact > 0 and ax < 0 and u > 0
assert abs((M+m)*u + m*a*np.cos(y0[1])*z) < 1e-12
assert omega[0] < min(uncoupled) and omega[1] > max(uncoupled)
assert np.allclose([2.913,3.213],uncoupled,atol=.0005)
print("Ratios:", a*omega**2/(g-a*omega**2))

def turn(t, y):
    return y[2]
turn.direction = -1
turn.terminal = True
sol = solve_ivp(rhs, (0, 3), y0, events=turn, rtol=1e-12, atol=1e-13, max_step=.01)
print("First turning point:", sol.t_events[0][0], sol.y_events[0][0][0])

dt = .0005
y = y0.copy()
e0 = energy(y)
print(f"E0={e0:.9f} J")
err = 0.
for n in range(round(120/dt)):
    t = n*dt
    p = rhs(t, y)
    q = rhs(t+dt/2, y+dt*p/2)
    r = rhs(t+dt/2, y+dt*q/2)
    s = rhs(t+dt, y+dt*r)
    y += dt*(p+2*q+2*r+s)/6
    err = max(err, abs(energy(y)-e0))
print(f"Independent RK4, dt={dt}: max |ΔE|={err:.12g} J")
print(f"Relative energy error: {err/abs(e0):.12g}")
assert err < 1.3e-9
