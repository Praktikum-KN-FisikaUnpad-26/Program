import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm

c = 1.0
L = 1.0
N = 80
C = 0.60       # Syarat kestabilan (CFL): C <= 0.707
dx = L / (N - 1)
dt = C * dx / c
nt = 170

x = np.linspace(0, L, N)
X, Y = np.meshgrid(x, x)
snap = [0, 30, 60, 110, 170]
data = {}

u = np.exp(-280 * ((X - 0.5)**2 + (Y - 0.5)**2))
u_old = u.copy()

u[0, :] = 0.0
u[-1, :] = 0.0
u[:, 0] = 0.0
u[:, -1] = 0.0

u_old[0, :] = 0.0
u_old[-1, :] = 0.0
u_old[:, 0] = 0.0
u_old[:, -1] = 0.0

for n in range(nt + 1):
    if n in snap:
        data[n] = u.copy()
        
    u_new = np.zeros_like(u)
    
    # Diskritisasi CTCS 2D
    u_new[1:-1, 1:-1] = 2 * u[1:-1, 1:-1] - u_old[1:-1, 1:-1] + C**2 * (
        u[1:-1, 2:] + u[1:-1, :-2] + u[2:, 1:-1] + u[:-2, 1:-1] - 4 * u[1:-1, 1:-1]
    )
    
    u_old = u.copy()
    u = u_new.copy()

vlim = max(np.percentile(np.abs(np.concatenate([data[n].ravel() for n in snap])), 88), 0.04)
norm = TwoSlopeNorm(vmin=-vlim, vcenter=0, vmax=vlim)
fig, ax = plt.subplots(2, len(snap), figsize=(14, 6), constrained_layout=True, gridspec_kw={"height_ratios": [1, 0.75]})

for j, n in enumerate(snap):
    im = ax[0, j].imshow(data[n], origin="lower", extent=[0, L, 0, L], cmap="seismic", norm=norm, interpolation="bilinear")
    ax[0, j].contour(X, Y, data[n], levels=np.linspace(-vlim, vlim, 7), colors="black", linewidths=0.45, alpha=0.7)
    ax[0, j].set(title=f"2D, n = {n}", xlabel="x", ylabel="y")
    
    ymax = max(np.max(np.abs(data[n][N//2, :])), 0.05)
    ax[1, j].plot(x, data[n][N//2, :], color=["navy", "blue", "purple", "red", "darkred"][j], lw=2.3)
    ax[1, j].axhline(0, color="black", lw=0.7)
    ax[1, j].set(title=f"1D, n = {n}", xlabel="x", ylabel="u", ylim=(-1.2*ymax, 1.2*ymax))
    ax[1, j].grid(alpha=0.3)

fig.colorbar(im, ax=ax[0, :], shrink=0.8, label="Simpangan u")
fig.suptitle("Gelombang 2D - CTCS: Snapshot 2D dan Irisan 1D per Langkah")
plt.show()
