import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import PowerNorm

D, L, Nx = 0.01, 1.0, 160
dx = L/(Nx-1)
k = 0.48                       # stabil: k <= 0.5
dt = k*dx**2/D
nt = 1200

x = np.linspace(0, L, Nx)
u = np.zeros(Nx)

snap = [0, 150, 350, 700, 1200]
data = {}
hist = []

for n in range(nt+1):
    u[0], u[-1] = 1.0, 0.0     # kiri panas, kanan dingin

    if n in snap:
        data[n] = u.copy()
    if n % 10 == 0:
        hist.append(u.copy())

    un = u.copy()
    u[1:-1] = un[1:-1] + k*(un[2:] - 2*un[1:-1] + un[:-2])

hist = np.array(hist)
colors = plt.cm.inferno(np.linspace(0.15, 0.9, len(snap)))

fig, ax = plt.subplots(1, 2, figsize=(11, 4), constrained_layout=True)

# Plot utama: profil suhu seperti versi awal
for c, n in zip(colors, snap):
    ax[0].plot(x, data[n], color=c, lw=2.2, label=f"n = {n}")

ax[0].set_title("Profil Suhu pada Kawat")
ax[0].set_xlabel("x")
ax[0].set_ylabel("Suhu u")
ax[0].grid(alpha=0.3)
ax[0].legend(fontsize=8)

# Plot tambahan: evolusi suhu terhadap waktu
im = ax[1].imshow(
    hist,
    origin="lower",
    aspect="auto",
    extent=[0, L, 0, nt*dt],
    cmap="inferno",
    norm=PowerNorm(gamma=0.45, vmin=0, vmax=1),
    interpolation="bilinear"
)

ax[1].set_title("Evolusi Suhu")
ax[1].set_xlabel("x")
ax[1].set_ylabel("waktu t")
fig.colorbar(im, ax=ax[1], label="Suhu u")

fig.suptitle("Difusi 1D - FTCS: Panas Mengalir dari Kiri ke Kanan")
plt.show()