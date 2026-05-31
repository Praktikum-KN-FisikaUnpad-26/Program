import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm

c, L, N = 1.0, 1.0, 80
dx = L/(N-1)
C = 0.60
dt = C*dx/c
nt = 170

x = y = np.linspace(0, L, N)
X, Y = np.meshgrid(x, y)

u = np.exp(-280*((X-0.5)**2 + (Y-0.5)**2))
u_old = u.copy()

u[[0, -1], :] = u[:, [0, -1]] = 0
u_old[[0, -1], :] = u_old[:, [0, -1]] = 0

snap = [0, 30, 60, 110, 170]
data = {}

for n in range(nt+1):
    if n in snap:
        data[n] = u.copy()

    lap = (
        u[1:-1, 2:] + u[1:-1, :-2]
        + u[2:, 1:-1] + u[:-2, 1:-1]
        - 4*u[1:-1, 1:-1]
    )

    u_new = np.zeros_like(u)
    u_new[1:-1, 1:-1] = (
        2*u[1:-1, 1:-1]
        - u_old[1:-1, 1:-1]
        + C**2*lap
    )

    u_old, u = u, u_new

mid = N//2

vlim = np.percentile(
    np.abs(np.concatenate([data[n].ravel() for n in snap])),
    88
)
vlim = max(vlim, 0.04)

norm = TwoSlopeNorm(vmin=-vlim, vcenter=0, vmax=vlim)

fig, ax = plt.subplots(
    2, len(snap),
    figsize=(14, 6),
    constrained_layout=True,
    gridspec_kw={"height_ratios": [1, 0.75]}
)

line_colors = ["navy", "blue", "purple", "red", "darkred"]

for j, n in enumerate(snap):
    # 2D TIDAK DIUBAH
    im = ax[0, j].imshow(
        data[n],
        origin="lower",
        extent=[0, L, 0, L],
        cmap="seismic",
        norm=norm,
        interpolation="bilinear"
    )

    ax[0, j].contour(
        X, Y, data[n],
        levels=np.linspace(-vlim, vlim, 7),
        colors="black",
        linewidths=0.45,
        alpha=0.7
    )

    ax[0, j].set_title(f"2D, n = {n}")
    ax[0, j].set_xlabel("x")
    ax[0, j].set_ylabel("y")

    # 1D per frame, warna dibuat manual agar tidak putih
    line = data[n][mid, :]
    ymax = max(np.max(np.abs(line)), 0.05)

    ax[1, j].plot(x, line, color=line_colors[j], lw=2.3)
    ax[1, j].axhline(0, color="black", lw=0.7)
    ax[1, j].set_ylim(-1.2*ymax, 1.2*ymax)
    ax[1, j].set_title(f"1D, n = {n}")
    ax[1, j].set_xlabel("x")
    ax[1, j].set_ylabel("u")
    ax[1, j].grid(alpha=0.3)

fig.colorbar(im, ax=ax[0, :], shrink=0.8, label="Simpangan u")
fig.suptitle("Gelombang 2D - CTCS: Snapshot 2D dan Irisan 1D per Langkah")
plt.show()