"""Regenerate the three quantitative figures from the Python reference model."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import verify
OUT=Path(__file__).resolve().parent/"assets"
plt.rcParams.update({"font.family":"serif","font.size":9,"mathtext.fontset":"cm","pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False,"axes.edgecolor":"#8ca0ad","axes.grid":True,"grid.color":"#d9e3e8","grid.linewidth":.55,"axes.axisbelow":True})
COLORS=("#086579","#bb542b")
def save(fig,name):
    fig.savefig(OUT/name);plt.close(fig)
def main():
    f=np.sqrt(np.sort(np.roots([verify.M*verify.a,-((verify.M+verify.m)*verify.g+2*verify.k*verify.a),2*verify.k*verify.g])))
    r=verify.a*f*f/(verify.g-verify.a*f*f)
    phase=np.linspace(0,1,400)
    fig,axs=plt.subplots(1,2,figsize=(5.58,2.35),sharey=True,layout="constrained")
    for j,ax in enumerate(axs):
        X=4/abs(r[j])*np.cos(2*np.pi*phase)
        ax.plot(phase,X,c=COLORS[0],lw=1.15)
        ax.plot(phase,r[j]*X,c=COLORS[1],ls="--",lw=1.15)
        ax.set_title(("Modo lento" if j==0 else "Modo rápido")+f" ({f[j]:.3f} rad/s)",fontsize=9)
        ax.set_xlabel("Fração do período");ax.set_xticks([0,.25,.5,.75,1])
    axs[0].set_ylabel("Deslocamento (cm)")
    save(fig,"ring_modes.pdf")
    fig,axs=plt.subplots(2,1,figsize=(5.67,3.05),sharex=True,layout="constrained")
    for j,(name,label) in enumerate([("bead_displaced_12s.csv","Partícula solta a 60°"),("ring_displaced_12s.csv","Anel solto a 0,45 m")]):
        t,X,theta,*_=np.loadtxt(OUT/name,delimiter=",",skiprows=1).T
        for ax,y in zip(axs,[X,np.degrees(theta)]):
            ax.plot(t,y,c=COLORS[j],ls="-" if j==0 else "--",lw=1.15,label=label)
    axs[0].legend(loc="lower center",bbox_to_anchor=(.5,1),ncol=2,frameon=False,fontsize=8)
    axs[0].set_ylabel("$X$ (m)");axs[1].set_ylabel(r"$\theta$ (°)");axs[1].set_xlabel("$t$ (s)")
    axs[1].set_xlim(0,12);save(fig,"ring_runs.pdf")
    fig,ax=plt.subplots(figsize=(5.53,2.30),layout="constrained")
    ratios=f*f/(verify.g-verify.a*f*f)
    for j,qdeg in enumerate([6,60]):
        q=np.radians(qdeg);data=verify.run([0,q,0,0],12);t=data[:,0]
        lin=q*(ratios[0]*np.cos(f[0]*t)-ratios[1]*np.cos(f[1]*t))/(ratios[0]-ratios[1])
        ax.plot(t,(data[:,2]-lin)/q,c=COLORS[j],ls="-" if j==0 else "--",lw=1.15,label=rf"$\theta_0={qdeg}^\circ$")
    ax.legend(loc="lower center",bbox_to_anchor=(.5,1),ncol=2,frameon=False)
    ax.set(xlabel="Tempo (s)",ylabel=r"$(\theta-\theta_{\rm lin})/\theta_0$",xlim=(0,12))
    save(fig,"ring_error.pdf")
if __name__=="__main__": main()
