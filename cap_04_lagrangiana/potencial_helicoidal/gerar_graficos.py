"""Regenerate the three quantitative figures from verified Cartesian CSVs."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import verify
OUT=Path(__file__).resolve().parent/"assets"
plt.rcParams.update({"font.family":"serif","font.size":9,"mathtext.fontset":"cm","pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False,"axes.edgecolor":"#8ca0ad","axes.grid":True,"grid.color":"#d9e3e8","grid.linewidth":.55,"axes.axisbelow":True})
COLORS=("#086579","#bb542b")
def save(fig,name):
    fig.savefig(OUT/name);plt.close(fig)
def load(name):
    return np.loadtxt(OUT/name,delimiter=",",skiprows=1).T
def main():
    records=[load("exact_12s.csv"),load("perturbed_12s.csv")]
    t,x,y,z,vx,vy,vz,*_=records[1]
    angular=verify.m*(x*vy-y*vx); axial=verify.m*vz/verify.kappa
    fig,ax=plt.subplots(figsize=(5.70,2.33),layout="constrained")
    ax.plot(t,angular-angular[0],c=COLORS[0],label=r"$\Delta p_\varphi$",lw=1.2)
    ax.plot(t,axial-axial[0],c=COLORS[1],ls="--",label=r"$\Delta p_z/\kappa$",lw=1.2)
    ax.legend(loc="lower center",bbox_to_anchor=(.5,1),frameon=False,ncol=2)
    ax.set(xlabel="Tempo (s)",ylabel=r"Variação (kg m$^2$/s)",xlim=(0,12))
    save(fig,"helix_exchange.pdf")
    fig,axs=plt.subplots(2,1,figsize=(5.58,3.05),sharex=True,layout="constrained")
    fig2,axs2=plt.subplots(1,2,figsize=(5.53,2.29),layout="constrained")
    for i,d in enumerate(records):
        t,x,y,z,vx,vy,vz,*_=d
        rho=np.hypot(x,y);drho=(x*vx+y*vy)/rho
        style="-" if i==0 else "--";label=("Hélice exata","Órbita perturbada")[i]
        axs[0].plot(t,rho,c=COLORS[i],ls=style,lw=1.2,label=label)
        axs[1].plot(t,z-t/verify.kappa,c=COLORS[i],ls=style,lw=1.2)
        axs2[0].plot(x,y,c=COLORS[i],ls=style,lw=1.1)
        if i==0: axs2[1].scatter(rho[0],drho[0],c=COLORS[i],s=15,zorder=4)
        else: axs2[1].plot(rho,drho,c=COLORS[i],ls=style,lw=1.1)
    axs[0].legend(loc="lower center",bbox_to_anchor=(.5,1),frameon=False,ncol=2)
    axs[0].set_ylabel(r"$\rho$ (m)");axs[1].set_ylabel(r"$\Delta z$ (m)");axs[1].set(xlabel="$t$ (s)",xlim=(0,12))
    save(fig,"helix_runs.pdf")
    axs2[0].set(xlabel="$x$ (m)",ylabel="$y$ (m)",aspect="equal")
    axs2[1].set(xlabel=r"$\rho$ (m)",ylabel=r"$\dot\rho$ (m/s)")
    save(fig2,"helix_projection.pdf")
if __name__=="__main__": main()
