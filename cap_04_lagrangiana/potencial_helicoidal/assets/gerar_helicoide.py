"""Scientific vector figure: helicoid and exact helical orbit.
The axial scale is schematic; the pitch b is one complete revolution.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.patches import FancyArrowPatch, Arc
from matplotlib import rcParams
rcParams.update({'font.family':'serif','font.size':11,'mathtext.fontset':'cm','pdf.fonttype':42})
fig=plt.figure(figsize=(7.1,2.05))
ax=fig.add_axes([0.01,0.015,0.66,0.97])
ax.set_aspect('equal'); ax.axis('off')
az=np.deg2rad(-52); el=np.deg2rad(17)
# Orthographic camera, z compressed to show one full pitch clearly.
B=2.10
right=np.array([-np.sin(az),np.cos(az),0.])
up=np.array([-np.sin(el)*np.cos(az),-np.sin(el)*np.sin(az),np.cos(el)])
depth=np.array([np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)])
def xyz(r,t):
    return np.stack(np.broadcast_arrays(r*np.cos(t),r*np.sin(t),B*t/(2*np.pi)),axis=-1)
def proj(p): return np.stack((p@right,p@up),axis=-1)
def line(p,**kw):
    xy=proj(p); ax.plot(xy[...,0],xy[...,1],**kw)
def arrow(a,b,color='#252525',lw=1.05,style='-|>',ms=10):
    ax.add_patch(FancyArrowPatch(proj(a),proj(b),arrowstyle=style,mutation_scale=ms,color=color,lw=lw,zorder=8))
def label(p,s,dx=0,dy=0,**kw):
    x,y=proj(np.asarray(p)); ax.text(x+dx,y+dy,s,ha=kw.pop('ha','center'),va=kw.pop('va','center'),zorder=12,**kw)
T=np.linspace(-0.35,2*np.pi+0.35,94)
Rs=np.linspace(-1.12,1.12,12)
polys=[]; colors=[]; depths=[]
for j in range(len(T)-1):
    for i in range(len(Rs)-1):
        p=xyz(np.array([Rs[i],Rs[i+1],Rs[i+1],Rs[i]]),np.array([T[j],T[j],T[j+1],T[j+1]]))
        polys.append(proj(p)); depths.append(p.mean(axis=0)@depth)
        c=.72 if Rs[i]>=0 else .88
        colors.append((c,c,c,.53))
order=np.argsort(depths)
ax.add_collection(PolyCollection([polys[i] for i in order],facecolors=[colors[i] for i in order],edgecolors=(.45,.45,.45,.27),linewidths=.23,zorder=2))
line(xyz(np.zeros(2),np.array([-.8,7.2])),color='.4',ls='--',lw=.8,zorder=3)
arrow(np.array([0,0,B*6.8/(2*np.pi)]),np.array([0,0,B*7.65/(2*np.pi)]),color='.2')
label([0,0,B*7.65/(2*np.pi)],'$z$',dy=.13)
line(xyz(1,T),color='#183746',lw=1.75,zorder=5)
# A complete pitch labeled with vertical dimension.
t0=.08
p0=xyz(1,t0); p1=xyz(1,t0+2*np.pi)
q0=proj(p0); q1=proj(p1)
xd=max(q0[0],q1[0])+0.65
for q in (q0,q1):
    ax.plot([q[0],xd],[q[1],q[1]],ls=':',color='.38',lw=.8,zorder=7)
ax.add_patch(FancyArrowPatch((xd,q0[1]),(xd,q1[1]),arrowstyle='<->',mutation_scale=9,lw=.9,color='.2',zorder=8))
ax.text(xd+.12,(q0[1]+q1[1])/2,'$b$',va='center',ha='left')
# Mark particle and exact tangent for positive angular speed.
t=1.0; p=xyz(1,t); o=xyz(0,t)
line(np.array([o,p]),color='.25',ls='--',lw=1.05,zorder=6)
label((o+p)/2,'$R$',dy=.12,dx=-.03)
q=proj(p); ax.scatter(*q,s=24,c='#162f43',edgecolor='white',linewidth=.5,zorder=10)
label(p,'$m$',dx=.14,dy=-.10)
vel=np.array([-np.sin(t),np.cos(t),B/(2*np.pi)])
end=p+.74*vel
arrow(p,end,color='#162f43',lw=1.35,ms=11)
label(end,r'$\mathbf{v}$',dx=-.03,dy=.13,color='#162f43')
ax.set_xlim(-1.6,2.05); ax.set_ylim(-.39,2.71)
# Transverse cross section.
bx=fig.add_axes([.70,.12,.27,.79]);bx.set_aspect('equal');bx.axis('off')
bx.set_xlim(-1.35,1.42);bx.set_ylim(-1.23,1.35)
a=np.linspace(0,2*np.pi,200);bx.plot(np.cos(a),np.sin(a),color='#183746',lw=1.1)
for end,s in [((1.32,0),'$x$'),((0,1.27),'$y$')]:
    bx.add_patch(FancyArrowPatch((0,0),end,arrowstyle='-|>',mutation_scale=9,lw=.8,color='.3'))
    bx.text(end[0]+(.07 if s=='$x$' else 0),end[1]+(.07 if s=='$y$' else 0),s,ha='center',va='center')
theta=t; p2=np.array([np.cos(theta),np.sin(theta)])
bx.plot([0,p2[0]],[0,p2[1]],color='.2',lw=.9)
bx.scatter(*p2,s=23,color='#162f43',zorder=5)
bx.text(.40,.40,'$R$',ha='center',va='bottom')
bx.add_patch(Arc((0,0),.54,.54,theta1=0,theta2=np.degrees(theta),color='.3',lw=.8))
bx.text(.4,.105,r'$\varphi$',ha='center',va='bottom')
bx.text(0,-1.18,'Projeção transversal',ha='center',va='center',fontsize=9)
from pathlib import Path
fig.savefig(Path(__file__).with_name('helix.pdf'),transparent=True)
