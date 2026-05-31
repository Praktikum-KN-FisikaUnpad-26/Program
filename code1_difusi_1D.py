import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import PowerNorm

D = 0.01
L = 1.0
Nx = 160
k = 0.48       # Syarat kestabilan: k <= 0.5
dx = L / (Nx - 1)
dt = k * dx**2 / D
nt = 1200

x = np.linspace(0, L, Nx)
u = np.zeros(Nx)

snap = [0, 150, 350, 700, 1200]
data = {}
hist = []

for n in range(nt + 1):
    u[0] = 1.0
    u[-1] = 0.0
    
    if n in snap:
        data[n] = u.copy()
    if n % 10 == 0:
        hist.append(u.copy())
    
    un = u.copy()
    
    # Diskritisasi FTCS 1D
    u[1:-1] = un[1:-1] + k * (un[2:] - 2 * un[1:-1] + un[:-2])

fig, ax = plt.subplots(1, 2, figsize=(11, 4), constrained_layout=True)
for c, n in zip(plt.cm.inferno(np.linspace(0.15, 0.9, len(snap))), snap):
    ax[0].plot(x, data[n], color=c, lw=2.2, label=f"n = {n}")

ax[0].set(title="Profil Suhu pada Kawat", xlabel="x", ylabel="Suhu u")
ax[0].grid(alpha=0.3)
ax[0].legend(fontsize=8)

im = ax[1].imshow(np.array(hist), origin="lower", aspect="auto", extent=[0, L, 0, nt*dt],
                  cmap="inferno", norm=PowerNorm(0.45, 0, 1), interpolation="bilinear")
ax[1].set(title="Evolusi Suhu", xlabel="x", ylabel="waktu t")
fig.colorbar(im, ax=ax[1], label="Suhu u")
fig.suptitle("Difusi 1D - FTCS: Panas Mengalir dari Kiri ke Kanan")
plt.show()
