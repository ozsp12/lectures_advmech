"""Modelo físico, verificações e reprodução dos recursos da aula.

Execute python modelo.py --help para consultar as opções.
"""
import argparse
import contextlib
import hashlib
import io
import json
import platform
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets"
RES = ASSETS = OUT


# Modelo físico e verificação de referência
m,U0,b=1.,.6,7.5
kappa=2*np.pi/b
DT=1/480

def rhs(y):
    x,y,z,u,v,w=y
    c,s=np.cos(kappa*z),np.sin(kappa*z)
    return np.array([u,v,w,-U0*c/m,-U0*s/m,kappa*U0*(x*s-y*c)/m])

def rk4(y):
    k1=rhs(y); k2=rhs(y+DT*k1/2); k3=rhs(y+DT*k2/2); k4=rhs(y+DT*k3)
    return y+DT*(k1+2*k2+2*k3+k4)/6

def invariants(y):
    x,y,z,u,v,w=y
    E=m*(u*u+v*v+w*w)/2+U0*(x*np.cos(kappa*z)+y*np.sin(kappa*z))
    return np.array([E,m*(x*v-y*u+w/kappa)])

def verificar():
    OUT.mkdir(exist_ok=True); results={}
    for label,v0 in {"exact":.60,"perturbed":.64}.items():
        y=np.array([.6,0,0,0,v0,1/kappa]); initial=invariants(y); rows=[]
        for i in range(round(120/DT)+1):
            if i%8==0:
                rows.append([i*DT,*y,*(invariants(y)-initial)])
            y=rk4(y)
        data=np.array(rows); drift=np.max(np.abs(data[:,-2:]),axis=0)
        assert np.all(drift < 1e-11),drift
        rho=np.hypot(data[:,1],data[:,2])
        if label=="exact":
            assert np.max(np.abs(rho-.6))<1e-9
            assert np.max(np.abs(data[:,3]-data[:,0]/kappa))<1e-9
        np.savetxt(OUT/(label+"_12s.csv"),data[:721],delimiter=",",header="t_s,x_m,y_m,z_m,vx_m_s,vy_m_s,vz_m_s,energy_error_J,Lambda_error_kg_m2_s",comments="")
        results[label]={"max_sampled_energy_error_J_120s":float(drift[0]),"max_sampled_screw_momentum_error_kg_m2_s_120s":float(drift[1]),"rho_at_6s_m":float(rho[360]),"z_at_6s_m":float(data[360,3]),"max_radial_deviation_from_initial_m":float(np.max(np.abs(rho-.6)))}
    results["status"]="PASS"
    (OUT/"verification.json").write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(results,indent=2))


# Verificação complementar independente
def _estabilidade():
    m,U0,R,b=1.,.6,.6,7.5
    kappa=2*np.pi/b
    Omega=np.sqrt(U0/(m*R))
    v=Omega/kappa
    def rhs(t,s):
        x,y,z,vx,vy,vz=s
        c,sn=np.cos(kappa*z),np.sin(kappa*z)
        return [vx,vy,vz,-U0*c/m,-U0*sn/m,kappa*U0*(x*sn-y*c)/m]
    def invariants(s):
        x,y,z,vx,vy,vz=s
        E=.5*m*(vx*vx+vy*vy+vz*vz)+U0*(x*np.cos(kappa*z)+y*np.sin(kappa*z))
        L=m*(x*vy-y*vx+vz/kappa)
        return E,L
    print(f"kappa={kappa:.12f}  Omega={Omega:.12f}  v={v:.12f}")
    t=np.linspace(0,120,12001)
    for name,vy0 in [('exact',R*Omega),('perturbed',.64)]:
        y0=[R,0,0,0,vy0,v]
        sol=solve_ivp(rhs,(0,120),y0,method='DOP853',t_eval=t,rtol=1e-12,atol=1e-13,max_step=.05)
        rho=np.hypot(sol.y[0],sol.y[1])
        E,L=invariants(sol.y)
        print(f"{name}: rho(6)={rho[600]:.12f}, z(6)={sol.y[2,600]:.12f}")
        print(f"  rho range (sampled)={rho.min():.9f} .. {rho.max():.9f}")
        print(f"  max dE={abs(E-E[0]).max():.3e}, max dLambda={abs(L-L[0]).max():.3e}")
        assert abs(E-E[0]).max()<1e-9 and abs(L-L[0]).max()<1e-9
    a=(kappa*R)**2
    s=np.roots([1,2-a,1-3*a])
    print(f"a={a:.12f}, threshold b={2*np.pi*np.sqrt(3)*R:.12f}, s roots={s}")
    assert a<1/3 and (s<0).all()
    # Camera handedness: right × up = vector toward observer.
    yaw,elev=-.38,.43
    right=np.array([np.sin(yaw),np.cos(yaw),0])
    up=np.array([-np.cos(yaw)*np.sin(elev),np.sin(yaw)*np.sin(elev),np.cos(elev)])
    viewer=np.array([np.cos(yaw)*np.cos(elev),-np.sin(yaw)*np.cos(elev),np.sin(elev)])
    assert np.allclose(np.cross(right,up),viewer)
    print("Camera: right × up = viewer; right-handed projection PASS")

def verificar_estabilidade():
    report = io.StringIO()
    with contextlib.redirect_stdout(report):
        _estabilidade()
    result = report.getvalue()
    (OUT / "verificacao_complementar.txt").write_text(result, encoding="utf-8")
    print(result, end="")


# Figuras quantitativas
COLORS=("#086579","#bb542b")
def save(fig,name):
    import matplotlib.pyplot as plt
    fig.savefig(OUT/name);plt.close(fig)
def load(name):
    return np.loadtxt(OUT/name,delimiter=",",skiprows=1).T
def gerar_graficos():
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family":"serif","font.size":9,"mathtext.fontset":"cm","pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False,"axes.edgecolor":"#8ca0ad","axes.grid":True,"grid.color":"#d9e3e8","grid.linewidth":.55,"axes.axisbelow":True})
    records=[load("exact_12s.csv"),load("perturbed_12s.csv")]
    t,x,y,z,vx,vy,vz,*_=records[1]
    angular=m*(x*vy-y*vx); axial=m*vz/kappa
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
        axs[1].plot(t,z-t/kappa,c=COLORS[i],ls=style,lw=1.2)
        axs2[0].plot(x,y,c=COLORS[i],ls=style,lw=1.1)
        if i==0: axs2[1].scatter(rho[0],drho[0],c=COLORS[i],s=15,zorder=4)
        else: axs2[1].plot(rho,drho,c=COLORS[i],ls=style,lw=1.1)
    axs[0].legend(loc="lower center",bbox_to_anchor=(.5,1),frameon=False,ncol=2)
    axs[0].set_ylabel(r"$\rho$ (m)");axs[1].set_ylabel(r"$\Delta z$ (m)");axs[1].set(xlabel="$t$ (s)",xlim=(0,12))
    save(fig,"helix_runs.pdf")
    axs2[0].set(xlabel="$x$ (m)",ylabel="$y$ (m)",aspect="equal")
    axs2[1].set(xlabel=r"$\rho$ (m)",ylabel=r"$\dot\rho$ (m/s)")
    save(fig2,"helix_projection.pdf")


# Ilustração: gerar_capa
def gerar_capa():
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
    fig.savefig(OUT / 'helicoid_cover.pdf',transparent=True)

    plt.close(fig)


# Ilustração: gerar_helicoide
def gerar_helicoide():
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
    fig.savefig(OUT / 'helix.pdf',transparent=True)

    plt.close(fig)


# Validação do simulador HTML
HTML = ASSETS / "potencial_helicoidal.html"
JS = r"""
const fs=require("fs"), vm=require("vm");
const source=fs.readFileSync(process.argv[1],"utf8").split("<script>")[1].split("const select =")[0];
const ctx=vm.createContext({});
vm.runInContext(source,ctx);
const out=vm.runInContext(`[0,1].map(j=>{
  const r=newRun(MODEL,MODEL.presets[j][1],j), rows=[];
  for(let i=0;i<=720;i++){rows.push(r.state.slice());if(i<720)tickRun(r);}
  return rows;
})`,ctx);
console.log(JSON.stringify(out));
"""
def verificar_html():
    rows=np.array(json.loads(subprocess.run(["node","-e",JS,str(HTML)],check=True,text=True,capture_output=True).stdout))
    result={"comparison":"Two HTML presets vs independently integrated Python CSVs at 60 Hz for 12 s","html":HTML.name,"tolerance_absolute_per_component":1e-7,"cases":{}}
    for i,name in enumerate(['exact_12s.csv', 'perturbed_12s.csv']):
        csv=np.loadtxt(ASSETS/name,delimiter=",",skiprows=1)
        ref=csv[:,1:1+rows.shape[-1]]
        errs=np.max(np.abs(rows[i]-ref),axis=0)
        assert np.all(errs<1e-7), (name,errs)
        result["cases"][name]={"max_absolute_error_by_state_component":errs.tolist()}
    result["status"]="PASS"
    (ASSETS/"verificacao_html.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


# Vídeos e proveniência da renderização
FPS = 30
CONFIG = {'model': {'m_kg': 1, 'U0_N': 0.6, 'b_m': 7.5, 'initial_position_m': [0.6, 0, 0], 'exact_vy_m_s': 0.6, 'perturbed_vy_m_s': 0.64, 'vx_m_s': 0, 'vz_m_s': 'b/(2*pi)', 'physical_duration_s': 12, 'pause_at_s': 6, 'pause_duration_s': 2}, 'videos': [('frames', 'helix-%04d.jpg', 420, 'helix_simulation.mp4')]}

def executar(args, **kwargs):
    return subprocess.run([str(x) for x in args], check=True, **kwargs)

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def capture(args, cwd=None):
    return executar(args, cwd=cwd, capture_output=True, text=True).stdout.strip()

def generate_states():
    import numpy as np
    frames=[]
    for vy in (.60,.64):
        y=np.array([.6,0,0,0,vy,1/kappa],dtype=float)
        row=[]
        for i in range(360):
            row.append(y.tolist())
            for _ in range(16):
                y=rk4(y)
        frames.append(row)
    return frames

def gerar_videos(output_dir=OUT):
    out = Path(output_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    # Node resolves the Canvas dependency relative to the actual script.
    # The working directory is temporary so historical posters are not overwritten.
    manifest = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "numpy": np.__version__, "scipy": scipy.__version__,
        "node": capture(["node", "--version"]),
        "canvas_entry": capture(["node", "-p", "require.resolve('@napi-rs/canvas')"], RES).split("node_modules/")[-1],
        "canvas_version": capture(["node", "-p", "require('@napi-rs/canvas/package.json').version"], RES),
        "ffmpeg": capture(["ffmpeg", "-version"]).splitlines()[0],
        "fps": FPS,
        "model": CONFIG["model"],
        "input_sha256": {str(p.relative_to(ROOT)): digest(p) for p in
            [Path(__file__).resolve(), RES / "render_video.cjs", RES / "video_engine.js"]},
        "outputs": {},
    }
    with tempfile.TemporaryDirectory(prefix="mecanica_frames_") as td:
        temp = Path(td)
        shutil.copy2(RES / "video_engine.js", temp)
        statefile = temp / "video_states.json"
        statefile.write_text(json.dumps(generate_states(),separators=(",",":"))+"\n",encoding="utf-8")
        manifest["states_sha256"] = digest(statefile)
        manifest["state_generation"] = "Python modelo.py: RK4, dt=1/480 s; estados amostrados a 30 Hz; modos lineares analíticos quando aplicável."
        shutil.copy2(statefile,out/"video_states.json")
        executar(["node", RES / "render_video.cjs"], cwd=temp)
        for item in CONFIG["videos"]:
            folder, pattern, count, name = item
            frames = sorted((temp / folder).glob("*.jpg"))
            if len(frames) != count:
                raise RuntimeError(f"{folder}: expected {count} frames, got {len(frames)}")
            if any(frame.name != pattern % i for i, frame in enumerate(frames)):
                raise RuntimeError(f"{folder}: inconsistent frame sequence")
            target = out / name
            encode = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                      "-framerate", str(FPS), "-start_number", "0", "-i", str(temp / folder / pattern),
                      "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                      "-preset", "medium", "-movflags", "+faststart", "-an", str(target)]
            executar(encode)
            probe = json.loads(capture(["ffprobe", "-v", "error", "-count_frames",
                "-show_streams", "-show_format", "-of", "json", target]))
            stream = next(s for s in probe["streams"] if s["codec_type"] == "video")
            if int(stream["nb_read_frames"]) != count or stream["codec_name"] != "h264":
                raise RuntimeError(f"invalid video stream: {name}")
            if any(s["codec_type"] == "audio" for s in probe["streams"]):
                raise RuntimeError(f"unexpected audio: {name}")
            manifest["outputs"][name] = {
                "sha256": digest(target), "frames": count, "duration_s": count/FPS,
                "width": stream["width"], "height": stream["height"], "codec": stream["codec_name"],
                "source_frames": f"{folder}/{pattern}", "encoding": "libx264, yuv420p, CRF 20, preset medium, no audio",
            }
    (out / "video_provenance.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(json.dumps(manifest["outputs"], indent=2))


# Interface de linha de comando

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("acao", nargs="?", default="tudo",
                        choices=["tudo", "verificar", "graficos", "videos", "html", "estabilidade"])
    parser.add_argument("--output-dir", type=Path, default=OUT,
                        help="Diretório de saída dos vídeos (padrão: assets/).")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    if args.acao in ("tudo", "verificar"):
        verificar()
    if args.acao in ("tudo", "estabilidade"):
        verificar_estabilidade()
    if args.acao in ("tudo", "graficos"):
        gerar_graficos()
        gerar_capa()
        gerar_helicoide()
    if args.acao in ("tudo", "html"):
        verificar_html()
    if args.acao in ("tudo", "videos"):
        gerar_videos(args.output_dir)


if __name__ == "__main__":
    main()
