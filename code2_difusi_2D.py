import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import PowerNorm

D, L, N = 0.01, 1.0, 75
dx = L/(N-1)
kx = ky = 0.24                 # stabil: kx + ky = 0.48 <= 0.5
dt = kx*dx**2/D
nt = 2600

u = np.zeros((N, N))
snap = [0, 300, 800, 1500, 2600]
data = {}

def batas(u):
    u[-1, :] = 1.0             # atas panas
    u[0, :] = 0.0              # bawah dingin
    u[:, 0] = u[:, 1]          # kiri terisolasi
    u[:, -1] = u[:, -2]        # kanan terisolasi
    return u

u = batas(u)

for n in range(nt+1):
    if n in snap:
        data[n] = u.copy()

    un = u.copy()
    u[1:-1, 1:-1] = (
        un[1:-1, 1:-1]
        + kx*(un[1:-1, 2:] - 2*un[1:-1, 1:-1] + un[1:-1, :-2])
        + ky*(un[2:, 1:-1] - 2*un[1:-1, 1:-1] + un[:-2, 1:-1])
    )
    u = batas(u)

x = y = np.linspace(0, L, N)
X, Y = np.meshgrid(x, y)
norm = PowerNorm(gamma=0.45, vmin=0, vmax=1)

fig, ax = plt.subplots(1, len(snap), figsize=(14, 3.5), constrained_layout=True)

for a, n in zip(ax, snap):
    im = a.imshow(
        data[n],
        origin="lower",
        extent=[0, L, 0, L],
        cmap="inferno",
        norm=norm,
        interpolation="bilinear"
    )

    a.contour(
        X, Y, data[n],
        levels=np.linspace(0.1, 0.9, 9),
        colors="white",
        linewidths=0.55,
        alpha=0.8
    )

    a.set_title(f"n = {n}")
    a.set_xlabel("x")
    a.set_ylabel("y")

fig.colorbar(im, ax=ax, label="Suhu u")
fig.suptitle("Difusi 2D - FTCS: Panas Merambat dari Atas ke Bawah")
plt.show()