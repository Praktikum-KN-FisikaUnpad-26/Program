import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import PowerNorm

D = 0.01
L = 1.0
N = 75
kx = 0.24      # Syarat kestabilan: kx + ky <= 0.5
ky = 0.24
dx = L / (N - 1)
dt = kx * dx**2 / D
nt = 2600

u = np.zeros((N, N))
snap = [0, 300, 800, 1500, 2600]
data = {}

def batas(u):
    u[-1, :] = 1.0
    u[0, :] = 0.0
    u[:, 0] = u[:, 1]
    u[:, -1] = u[:, -2]
    return u

u = batas(u)

for n in range(nt + 1):
    if n in snap:
        data[n] = u.copy()
        
    un = u.copy()
    
    # Diskritisasi FTCS 2D
    u[1:-1, 1:-1] = (
        un[1:-1, 1:-1] 
        + kx * (un[1:-1, 2:] - 2 * un[1:-1, 1:-1] + un[1:-1, :-2]) 
        + ky * (un[2:, 1:-1] - 2 * un[1:-1, 1:-1] + un[:-2, 1:-1])
    )
    
    u = batas(u)

X, Y = np.meshgrid(np.linspace(0, L, N), np.linspace(0, L, N))
fig, ax = plt.subplots(1, len(snap), figsize=(14, 3.5), constrained_layout=True)

for a, n in zip(ax, snap):
    im = a.imshow(data[n], origin="lower", extent=[0, L, 0, L], cmap="inferno",
                  norm=PowerNorm(0.45, 0, 1), interpolation="bilinear")
    a.contour(X, Y, data[n], levels=np.linspace(0.1, 0.9, 9), colors="white", linewidths=0.55, alpha=0.8)
    a.set(title=f"n = {n}", xlabel="x", ylabel="y")

fig.colorbar(im, ax=ax, label="Suhu u")
fig.suptitle("Difusi 2D - FTCS: Panas Merambat dari Atas ke Bawah")
plt.show()
