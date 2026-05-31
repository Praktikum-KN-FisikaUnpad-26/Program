import numpy as np
import matplotlib.pyplot as plt

c = 1.0
L = 1.0
Nx = 260
C = 0.85       # Syarat kestabilan (CFL): C <= 1.0
dx = L / (Nx - 1)
dt = C * dx / c
nt = 520

x = np.linspace(0, L, Nx)
snap = [0, 90, 180, 320, 520]
data = {}

u_old = np.exp(-600 * (x - 0.25)**2)
u = np.exp(-600 * (x - 0.25 - c * dt)**2)

u_old[0] = 0.0
u_old[-1] = 0.0
u[0] = 0.0
u[-1] = 0.0

for n in range(nt + 1):
    if n in snap:
        data[n] = u.copy()
        
    u_new = np.zeros_like(u)
    
    # Diskritisasi CTCS 1D
    u_new[1:-1] = 2 * u[1:-1] - u_old[1:-1] + C**2 * (u[2:] - 2 * u[1:-1] + u[:-2])
    
    u_old = u.copy()
    u = u_new.copy()

plt.figure(figsize=(7.5, 4.2))
for col, n in zip(plt.cm.seismic(np.linspace(0.1, 0.9, len(snap))), snap):
    plt.plot(x, data[n], color=col, lw=2.2, label=f"n = {n}")

plt.axhline(0, color="black", lw=0.8)
plt.setp(plt.gca(), title="Gelombang 1D - CTCS: Pulsa Merambat pada Tali", xlabel="x", ylabel="Simpangan u", ylim=(-1.05, 1.05))
plt.grid(alpha=0.3)
plt.legend(fontsize=8)
plt.tight_layout()
plt.show()
