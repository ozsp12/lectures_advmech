"""Diagrama vetorial de um helicoide, projeção ortográfica esquemática."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

plt.rcParams.update({"font.family":"serif","font.size":12,"mathtext.fontset":"cm","pdf.fonttype":42})
fig, ax = plt.subplots(figsize=(5.3,5.0))
fig.subplots_adjust(left=.015,right=.985,bottom=.015,top=.985)
ax.set_xlim(-4,4); ax.set_ylim(-4,4.35); ax.set_aspect('equal'); ax.axis('off')
for a in np.arange(-4,4.01,.5):
    ax.plot([a,a],[-4,4],color='.9',lw=.35,zorder=0)
    ax.plot([-4,4],[a,a],color='.9',lw=.35,zorder=0)
# Signed radius u, azimuth t, z = bt/(2pi), with axial scale compressed.
def proj(u,t):
    return 2.2*u*np.cos(t), -3+t/np.pi+.55*u*np.sin(t)
t=np.linspace(0,6*np.pi,600)
for u in np.linspace(-1,1,11):
    ax.plot(*proj(u,t),color='.57',lw=.38)
for a in np.linspace(0,6*np.pi,85):
    ax.plot(*proj(np.array([-1.,1.]),a),color='.65',lw=.38)
ax.add_patch(FancyArrowPatch((0,-4),(0,4.30),arrowstyle='-|>',mutation_scale=11,color='.4',lw=.8,zorder=3))
ax.text(0,4.16,'$z$',ha='right',va='bottom',color='.25')
ax.plot(*proj(1,t),color='.08',lw=1.35,zorder=4)
for y in (-3,-1):
    ax.plot([2.2,3],[y,y],color='.3',lw=.65,ls=':')
ax.add_patch(FancyArrowPatch((3,-3),(3,-1),arrowstyle='<->',mutation_scale=10,color='.15',lw=.85))
ax.text(3.16,-2,'$b$',va='center')
ax.add_patch(FancyArrowPatch((0,1),(2.2,1),arrowstyle='-|>',mutation_scale=9,color='.15',lw=.85,zorder=5))
ax.text(1.1,1.12,'$R$',ha='center',va='bottom')
ax.scatter([2.2],[1],s=20,color='.08',zorder=6); ax.text(2.35,1,'$m$',va='center')
fig.savefig(Path(__file__).with_name('helicoid_cover.pdf'),transparent=True)
