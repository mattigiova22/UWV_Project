"""Draw the BlueROV2 Heavy thruster layout from the values in models/bluerov2_heavy/model.sdf.

Frame: Gazebo body frame FLU (x forward, y left, z up), origin at base_link.
Arrows = thruster joint axis (direction of a positive cmd_thrust is still to be
verified in simulation). Usage: python3 docs/plot_thruster_layout.py
"""
import os

import matplotlib.pyplot as plt
import numpy as np

# (x, y, z) position and joint axis in body frame, from the SDF link poses.
H = 0.7071
THR = {
    1: ((0.140, -0.092, 0.000), (-H, -H, 0)),
    2: ((0.140, 0.092, 0.000), (-H, H, 0)),
    3: ((-0.150, -0.092, 0.000), (H, -H, 0)),
    4: ((-0.150, 0.092, 0.000), (H, H, 0)),
    5: ((0.118, -0.215, 0.064), (0, 0, -1)),
    6: ((0.118, 0.215, 0.064), (0, 0, -1)),
    7: ((-0.118, -0.215, 0.064), (0, 0, -1)),
    8: ((-0.118, 0.215, 0.064), (0, 0, -1)),
}
SPIN = {1: 'CCW', 2: 'CCW', 3: 'CW', 4: 'CW', 5: 'CCW', 6: 'CW', 7: 'CW', 8: 'CCW'}
CT = {1: +1, 2: +1, 3: -1, 4: -1, 5: +1, 6: -1, 7: -1, 8: +1}
COM = (0.0, 0.0, 0.011)
COB = (0.0, 0.0, 0.060)
HB, VB = '#1f77b4', '#d62728'   # horizontal / vertical thrusters
L = 0.07                         # arrow length in the drawing


def frame(ax, a, b, la, lb, sa=1, sb=1):
    ax.annotate('', xy=(0, 0.09 * sb), xytext=(0, 0), arrowprops=dict(arrowstyle='->', color='k', lw=1.5))
    ax.annotate('', xy=(0.09 * sa, 0), xytext=(0, 0), arrowprops=dict(arrowstyle='->', color='k', lw=1.5))
    ax.text(0.095 * sa, -0.012, la, ha='center', va='top', fontsize=11, weight='bold')
    ax.text(0.008, 0.098 * sb, lb, ha='left', va='center', fontsize=11, weight='bold')


fig, axs = plt.subplots(1, 3, figsize=(19, 6.2), gridspec_kw=dict(width_ratios=[1.15, 1, 1]))

# ---------------- TOP VIEW: horizontal axis = -y (left is left on paper), vertical = x
ax = axs[0]
ax.set_title('Vista dall\'alto (top)  —  x avanti, y sinistra', fontsize=13)
ax.add_patch(plt.Rectangle((-0.2875, -0.2285), 0.575, 0.457, fill=False, ls='--', color='grey'))
ax.text(-0.28, 0.235, 'ingombro 0.575 x 0.457 m', color='grey', fontsize=9)
for i, (p, d) in THR.items():
    X, Y = -p[1], p[0]  # paper coords
    c = HB if i <= 4 else VB
    ax.plot(X, Y, 'o', ms=13, color=c, mfc='white', mew=2)
    ax.text(X, Y, str(i), ha='center', va='center', fontsize=9, weight='bold', color=c)
    if i <= 4:
        ax.annotate('', xy=(X - d[1] * L, Y + d[0] * L), xytext=(X, Y),
                    arrowprops=dict(arrowstyle='-|>', color=c, lw=2))
        ax.text(X + (0.03 if X > 0 else -0.03), Y - 0.035, f'{SPIN[i]}, Ct{"+" if CT[i] > 0 else "-"}',
                ha='center', fontsize=8, color=c)
    else:
        ax.text(X, Y - 0.03, f'asse -z ({SPIN[i]}, Ct{"+" if CT[i] > 0 else "-"})', ha='center', fontsize=8, color=c)
# angle annotation on thruster 2
p = THR[2][0]
X, Y = -p[1], p[0]
ax.plot([X, X], [Y, Y - 0.08], ':', color='k', lw=1)
ang = np.linspace(np.pi / 2 * 3, np.pi / 2 * 3 - np.pi / 4, 20)
ax.plot(X + 0.05 * np.cos(ang), Y + 0.05 * np.sin(ang), 'k', lw=1)
ax.text(X - 0.045, Y - 0.07, '45°', fontsize=10)
# dimensions
ax.annotate('', xy=(-0.092, 0.20), xytext=(0.092, 0.20), arrowprops=dict(arrowstyle='<->', color='k'))
ax.text(0, 0.205, '2 x 0.092', ha='center', fontsize=9)
ax.annotate('', xy=(-0.215, -0.20), xytext=(0.215, -0.20), arrowprops=dict(arrowstyle='<->', color='k'))
ax.text(0, -0.215, '2 x 0.215 (verticali)', ha='center', fontsize=9)
ax.annotate('', xy=(0.25, 0.14), xytext=(0.25, -0.15), arrowprops=dict(arrowstyle='<->', color='k'))
ax.text(0.255, 0.07, '+0.140', fontsize=9)
ax.text(0.255, -0.08, '-0.150', fontsize=9)
ax.annotate('', xy=(-0.25, 0.118), xytext=(-0.25, -0.118), arrowprops=dict(arrowstyle='<->', color='k'))
ax.text(-0.255, 0.0, '±0.118\n(vert.)', ha='right', fontsize=9)
frame(ax, 0, 0, '', 'x', sa=-1)
ax.text(-0.10, -0.012, 'y', ha='center', va='top', fontsize=11, weight='bold')
ax.text(0.01, -0.03, 'base_link\n(z verso di te)', fontsize=8)
ax.set_xlim(-0.33, 0.33)
ax.set_ylim(-0.25, 0.25)
ax.set_xticks([])
ax.set_yticks([])
ax.set_aspect('equal')

# ---------------- SIDE VIEW (from the right/starboard): horizontal = x, vertical = z
ax = axs[1]
ax.set_title('Vista laterale (da destra)  —  x avanti, z su', fontsize=13)
ax.add_patch(plt.Rectangle((-0.2285, -0.06), 0.457, 0.254, fill=False, ls='--', color='grey'))
# seen from starboard (-y): thrusters with y < 0 (1, 3, 5, 7) are in front -> draw them last
for k, i in enumerate((2, 4, 6, 8, 1, 3, 5, 7)):
    p, d = THR[i]
    c = HB if i <= 4 else VB
    ax.plot(p[0], p[2], 'o', ms=13, color=c, mfc='white', mew=2, zorder=10 + 2 * k)
    ax.text(p[0], p[2], str(i), ha='center', va='center', fontsize=8, weight='bold', color=c, zorder=11 + 2 * k)
    if i > 4:
        ax.annotate('', xy=(p[0], p[2] - L), xytext=(p[0], p[2]),
                    arrowprops=dict(arrowstyle='-|>', color=c, lw=2))
ax.text(0.14, -0.035, '1 (2 dietro)', ha='center', fontsize=8, color=HB)
ax.text(-0.15, -0.035, '3 (4 dietro)', ha='center', fontsize=8, color=HB)
ax.text(0.118, 0.10, '5 (6 dietro)', ha='center', fontsize=8, color=VB)
ax.text(-0.118, 0.10, '7 (8 dietro)', ha='center', fontsize=8, color=VB)
ax.plot(*COM[::2], 'kx', ms=10, mew=2)
ax.text(-0.01, COM[2] + 0.004, 'CoM z=+0.011', fontsize=8, ha='right')
ax.plot(*COB[::2], 'g+', ms=12, mew=2)
ax.text(-0.01, COB[2] + 0.004, 'CoB z=+0.060', fontsize=8, color='g', ha='right')
ax.annotate('', xy=(0.20, 0.0), xytext=(0.20, 0.064), arrowprops=dict(arrowstyle='<->', color='k'))
ax.text(0.205, 0.03, '0.064', fontsize=9)
frame(ax, 0, 0, 'x', 'z')
ax.set_xlim(-0.26, 0.26)
ax.set_ylim(-0.12, 0.2)
ax.set_xticks([])
ax.set_yticks([])
ax.set_aspect('equal')

# ---------------- FRONT VIEW (from the front, looking aft): horizontal = -y, vertical = z
ax = axs[2]
ax.set_title('Vista frontale (da davanti)  —  y sinistra, z su', fontsize=13)
ax.add_patch(plt.Rectangle((-0.2875, -0.06), 0.575, 0.254, fill=False, ls='--', color='grey'))
for i, (p, d) in THR.items():
    if i in (3, 4, 7, 8):
        continue  # hidden behind the front ones
    c = HB if i <= 4 else VB
    X = p[1]  # looking from the front, +y (left of the vehicle) is on the right of the paper
    ax.plot(X, p[2], 'o', ms=13, color=c, mfc='white', mew=2)
    ax.text(X, p[2], str(i), ha='center', va='center', fontsize=9, weight='bold', color=c)
    if i > 4:
        ax.annotate('', xy=(X, p[2] - L), xytext=(X, p[2]), arrowprops=dict(arrowstyle='-|>', color=c, lw=2))
ax.text(0.215, 0.10, '6 (8 dietro)', ha='center', fontsize=8, color=VB)
ax.text(-0.215, 0.10, '5 (7 dietro)', ha='center', fontsize=8, color=VB)
ax.text(0.092, -0.05, '2 (4 dietro)', ha='center', fontsize=8, color=HB)
ax.text(-0.092, -0.05, '1 (3 dietro)', ha='center', fontsize=8, color=HB)
ax.plot(0, COM[2], 'kx', ms=10, mew=2)
ax.plot(0, COB[2], 'g+', ms=12, mew=2)
ax.annotate('', xy=(0.0, 0.16), xytext=(0.215, 0.16), arrowprops=dict(arrowstyle='<->', color='k'))
ax.text(0.107, 0.165, '0.215', ha='center', fontsize=9)
frame(ax, 0, 0, 'y', 'z')
ax.set_xlim(-0.31, 0.31)
ax.set_ylim(-0.12, 0.2)
ax.set_xticks([])
ax.set_yticks([])
ax.set_aspect('equal')

fig.suptitle('BlueROV2 Heavy — layout thruster dal model.sdf (frame Gazebo FLU, origine base_link, misure in m). '
             'Frecce = asse del giunto (verso della spinta positiva da verificare in sim). '
             'Blu: orizzontali 1-4 a 45°, rosso: verticali 5-8.', fontsize=10.5, y=0.035)
fig.tight_layout(rect=(0, 0.07, 1, 1))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thruster_layout.png')
fig.savefig(out, dpi=130)
print(out)
