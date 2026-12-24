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
M, m, a, k, g = 2.4, .9, .95, 14., 9.81
DT = 1 / 480

def rhs(state):
    X, q, v, w = state
    s, c = np.sin(q), np.cos(q)
    # Solve the coupled Euler–Lagrange equations directly.
    mat = [[M+m, m*a*c], [m*a*c, m*a*a]]
    acc, alpha = np.linalg.solve(mat, [-2*k*X+m*a*s*w*w, -m*g*a*s])
    return np.array([v, w, acc, alpha])

def rk4(y):
    k1 = rhs(y); k2 = rhs(y + DT*k1/2)
    k3 = rhs(y + DT*k2/2); k4 = rhs(y + DT*k3)
    return y + DT*(k1+2*k2+2*k3+k4)/6

def energy(y):
    X,q,v,w = y
    return .5*(M+m)*v*v + m*a*np.cos(q)*v*w + .5*m*a*a*w*w + k*X*X - m*g*a*np.cos(q)

def run(y0, seconds=120):
    y = np.array(y0, dtype=float)
    e0 = energy(y)
    rows = []
    for i in range(round(seconds/DT)+1):
        if i % 8 == 0:
            rows.append([i*DT, *y, energy(y)-e0])
        y = rk4(y)
    return np.array(rows)

def verificar():
    OUT.mkdir(exist_ok=True)
    results = {}
    freq = np.sqrt(np.sort(np.roots([M*a,-((M+m)*g+2*k*a),2*k*g])))
    assert freq[0] < np.sqrt(g/a) < freq[1]
    results["normal_frequencies_rad_s"] = freq.tolist()
    for label, y0 in {"bead_displaced":[0,np.pi/3,0,0], "ring_displaced":[.45,0,0,0]}.items():
        y0 = np.array(y0); data=run(y0); drift = np.max(np.abs(data[:,-1]))
        assert drift < 2e-9, drift
        np.savetxt(OUT/(label+"_12s.csv"), data[:721], delimiter=",", header="t_s,X_m,theta_rad,V_m_s,omega_rad_s,energy_error_J", comments="")
        results[label]={"initial_accelerations":rhs(y0)[2:].tolist(),"theta_at_1s_deg":float(np.degrees(data[60,2])),"max_sampled_energy_error_J_120s":float(drift)}
    assert results["bead_displaced"]["initial_accelerations"][0] > 0
    assert abs(results["ring_displaced"]["initial_accelerations"][0]+a*results["ring_displaced"]["initial_accelerations"][1]) < 1e-12
    ratio=freq**2/(g-a*freq**2)
    for qdeg in [6,60]:
        q0=np.radians(qdeg); data=run([0,q0,0,0],12)
        t=data[:,0]
        lin=q0*(ratio[0]*np.cos(freq[0]*t)-ratio[1]*np.cos(freq[1]*t))/(ratio[0]-ratio[1])
        results[f"linear_error_{qdeg}deg_max_deg"]=float(np.max(np.abs(np.degrees(data[:,2]-lin))))
    results["status"]="PASS"
    (OUT/"verification.json").write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(results,indent=2))


# Verificação complementar independente
def _estabilidade():
    M, m, a, k, g = 2.4, .9, .95, 14., 9.81
    y0 = np.array([0., np.pi/3, 0., 0.])

    def rhs(t, y):
        x, q, v, w = y
        c, s = np.cos(q), np.sin(q)
        mat = np.array([[M+m, m*a*c], [m*a*c, m*a*a]])
        force = np.array([-2*k*x + m*a*s*w*w, -m*g*a*s])
        u, z = np.linalg.solve(mat, force)
        return np.array([v, w, u, z])

    def energy(y):
        x, q, v, w = y
        return .5*(M+m)*v*v + m*a*np.cos(q)*v*w + .5*m*a*a*w*w + k*x*x-m*g*a*np.cos(q)

    u, z = rhs(0., y0)[2:]
    print(f"Release: Xddot={u:.9f} m/s², thetaddot={z:.9f} rad/s²")
    omega = np.sqrt(np.sort(np.roots([M*a, -((M+m)*g+2*k*a), 2*k*g])))
    print("Frequencies:", omega)
    uncoupled = np.sqrt([2*k/(M+m), g/a])
    print("Without mixed term:", uncoupled)
    ax = u + a*np.cos(y0[1])*z
    contact = m*ax/(-np.sin(y0[1]))
    print(f"Bead horizontal acceleration: {ax:.9f} m/s²")
    print(f"Inward contact magnitude: {contact:.9f} N; reaction horizontal component: {contact*np.sin(y0[1]):.9f} N")
    assert contact > 0 and ax < 0 and u > 0
    assert abs((M+m)*u + m*a*np.cos(y0[1])*z) < 1e-12
    assert omega[0] < min(uncoupled) and omega[1] > max(uncoupled)
    assert np.allclose([2.913,3.213],uncoupled,atol=.0005)
    print("Ratios:", a*omega**2/(g-a*omega**2))

    def turn(t, y):
        return y[2]
    turn.direction = -1
    turn.terminal = True
    sol = solve_ivp(rhs, (0, 3), y0, events=turn, rtol=1e-12, atol=1e-13, max_step=.01)
    print("First turning point:", sol.t_events[0][0], sol.y_events[0][0][0])

    dt = .0005
    y = y0.copy()
    e0 = energy(y)
    print(f"E0={e0:.9f} J")
    err = 0.
    for n in range(round(120/dt)):
        t = n*dt
        p = rhs(t, y)
        q = rhs(t+dt/2, y+dt*p/2)
        r = rhs(t+dt/2, y+dt*q/2)
        s = rhs(t+dt, y+dt*r)
        y += dt*(p+2*q+2*r+s)/6
        err = max(err, abs(energy(y)-e0))
    print(f"Independent RK4, dt={dt}: max |ΔE|={err:.12g} J")
    print(f"Relative energy error: {err/abs(e0):.12g}")
    assert err < 1.3e-9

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
def gerar_graficos():
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family":"serif","font.size":9,"mathtext.fontset":"cm","pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False,"axes.edgecolor":"#8ca0ad","axes.grid":True,"grid.color":"#d9e3e8","grid.linewidth":.55,"axes.axisbelow":True})
    f=np.sqrt(np.sort(np.roots([M*a,-((M+m)*g+2*k*a),2*k*g])))
    r=a*f*f/(g-a*f*f)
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
    ratios=f*f/(g-a*f*f)
    for j,qdeg in enumerate([6,60]):
        q=np.radians(qdeg);data=run([0,q,0,0],12);t=data[:,0]
        lin=q*(ratios[0]*np.cos(f[0]*t)-ratios[1]*np.cos(f[1]*t))/(ratios[0]-ratios[1])
        ax.plot(t,(data[:,2]-lin)/q,c=COLORS[j],ls="-" if j==0 else "--",lw=1.15,label=rf"$\theta_0={qdeg}^\circ$")
    ax.legend(loc="lower center",bbox_to_anchor=(.5,1),ncol=2,frameon=False)
    ax.set(xlabel="Tempo (s)",ylabel=r"$(\theta-\theta_{\rm lin})/\theta_0$",xlim=(0,12))
    save(fig,"ring_error.pdf")


# Validação do simulador HTML
HTML = ASSETS / "anel_com_molas.html"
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
    for i,name in enumerate(['bead_displaced_12s.csv', 'ring_displaced_12s.csv']):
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
CONFIG = {'model': {'M_kg': 2.4, 'm_kg': 0.9, 'a_m': 0.95, 'k_N_m': 14, 'g_m_s2': 9.81, 'release': {'X0_m': 0, 'theta0_deg': 60, 'V0_m_s': 0, 'omega0_rad_s': 0, 'physical_duration_s': 12, 'pause_at_s': 0.64393019, 'pause_duration_s': 2}, 'linear_modes': {'amplitude_m': 0.08, 'duration_s': 8, 'slow_rad_s': 2.468411402191303, 'fast_rad_s': 4.446605000078706, 'slow_ratio_a_theta_X': 1.4393289093819088, 'fast_ratio_a_theta_X': -2.09319684459541}}, 'videos': [('release_frames', 'frame-%04d.jpg', 420, 'ring_release.mp4'), ('slow_frames', 'frame-%04d.jpg', 240, 'ring_slow.mp4'), ('fast_frames', 'frame-%04d.jpg', 240, 'ring_fast.mp4')]}

def executar(args, **kwargs):
    return subprocess.run([str(x) for x in args], check=True, **kwargs)

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def capture(args, cwd=None):
    return executar(args, cwd=cwd, capture_output=True, text=True).stdout.strip()

def generate_states():
    import numpy as np
    from scipy.integrate import solve_ivp
    initial = [0, np.pi/3, 0, 0]
    data = run(initial, 12)
    release = data[::2][:360, 1:5].tolist()
    turn_time = CONFIG["model"]["release"]["pause_at_s"]
    turn = solve_ivp(lambda t,y: rhs(y), (0, turn_time), initial,
                     t_eval=[turn_time], rtol=1e-12, atol=1e-13).y[:, -1].tolist()
    f = np.sqrt(np.sort(np.roots([M*a,
          -((M+m)*g+2*k*a),2*k*g])))
    ratio = a*f**2/(g-a*f**2)
    # a*theta/X = a*omega^2/(g-a*omega^2) (dimensionless)
    out={"release":release,"turn_time":turn_time,"turn":turn}
    t=np.arange(240)/FPS
    for label,w,r in zip(("slow","fast"),f,ratio):
        X=.08*np.cos(w*t); V=-.08*w*np.sin(w*t)
        out[label]=np.column_stack((X,r*X/a,V,r*V/a)).tolist()
    return out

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
    if args.acao in ("tudo", "html"):
        verificar_html()
    if args.acao in ("tudo", "videos"):
        gerar_videos(args.output_dir)


if __name__ == "__main__":
    main()
