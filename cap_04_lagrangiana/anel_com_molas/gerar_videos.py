"""Reproduce the lesson's silent MP4 files from its numerical renderer.

Usage: python gerar_videos.py [--output-dir PATH]
Requires Node.js, @napi-rs/canvas, FFmpeg and FFprobe.
"""
import argparse
import hashlib
import json
import platform
import numpy
import scipy
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RES = ROOT / "assets"
FPS = 30
CONFIG = {'model': {'M_kg': 2.4, 'm_kg': 0.9, 'a_m': 0.95, 'k_N_m': 14, 'g_m_s2': 9.81, 'release': {'X0_m': 0, 'theta0_deg': 60, 'V0_m_s': 0, 'omega0_rad_s': 0, 'physical_duration_s': 12, 'pause_at_s': 0.64393019, 'pause_duration_s': 2}, 'linear_modes': {'amplitude_m': 0.08, 'duration_s': 8, 'slow_rad_s': 2.468411402191303, 'fast_rad_s': 4.446605000078706, 'slow_ratio_a_theta_X': 1.4393289093819088, 'fast_ratio_a_theta_X': -2.09319684459541}}, 'videos': [('release_frames', 'frame-%04d.jpg', 420, 'ring_release.mp4'), ('slow_frames', 'frame-%04d.jpg', 240, 'ring_slow.mp4'), ('fast_frames', 'frame-%04d.jpg', 240, 'ring_fast.mp4')]}

def run(args, **kwargs):
    return subprocess.run([str(x) for x in args], check=True, **kwargs)

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def capture(args, cwd=None):
    return run(args, cwd=cwd, capture_output=True, text=True).stdout.strip()

def generate_states():
    import numpy as np
    from scipy.integrate import solve_ivp
    import verify
    initial = [0, np.pi/3, 0, 0]
    data = verify.run(initial, 12)
    release = data[::2][:360, 1:5].tolist()
    turn_time = CONFIG["model"]["release"]["pause_at_s"]
    turn = solve_ivp(lambda t,y: verify.rhs(y), (0, turn_time), initial,
                     t_eval=[turn_time], rtol=1e-12, atol=1e-13).y[:, -1].tolist()
    f = np.sqrt(np.sort(np.roots([verify.M*verify.a,
          -((verify.M+verify.m)*verify.g+2*verify.k*verify.a),2*verify.k*verify.g])))
    ratio = verify.a*f**2/(verify.g-verify.a*f**2)
    # a*theta/X = a*omega^2/(g-a*omega^2) (dimensionless)
    out={"release":release,"turn_time":turn_time,"turn":turn}
    t=np.arange(240)/FPS
    for label,w,r in zip(("slow","fast"),f,ratio):
        X=.08*np.cos(w*t); V=-.08*w*np.sin(w*t)
        out[label]=np.column_stack((X,r*X/verify.a,V,r*V/verify.a)).tolist()
    return out

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "videos_reproduzidos")
    args = parser.parse_args()
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    # Node resolves the Canvas dependency relative to the actual script.
    # The working directory is temporary so historical posters are not overwritten.
    manifest = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "numpy": numpy.__version__, "scipy": scipy.__version__,
        "node": capture(["node", "--version"]),
        "canvas_entry": capture(["node", "-p", "require.resolve('@napi-rs/canvas')"], RES).split("node_modules/")[-1],
        "canvas_version": capture(["node", "-p", "require('@napi-rs/canvas/package.json').version"], RES),
        "ffmpeg": capture(["ffmpeg", "-version"]).splitlines()[0],
        "fps": FPS,
        "model": CONFIG["model"],
        "input_sha256": {str(p.relative_to(ROOT)): digest(p) for p in
            [Path(__file__), RES / "render_video.cjs", RES / "video_engine.js", ROOT / "verify.py"]},
        "outputs": {},
    }
    with tempfile.TemporaryDirectory(prefix="mecanica_frames_") as td:
        temp = Path(td)
        shutil.copy2(RES / "video_engine.js", temp)
        statefile = temp / "video_states.json"
        statefile.write_text(json.dumps(generate_states(),separators=(",",":"))+"\n",encoding="utf-8")
        manifest["states_sha256"] = digest(statefile)
        manifest["state_generation"] = "Python verify.py: RK4, dt=1/480 s; estados amostrados a 30 Hz; modos lineares analíticos quando aplicável."
        shutil.copy2(statefile,out/"video_states.json")
        run(["node", RES / "render_video.cjs"], cwd=temp)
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
            run(encode)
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

if __name__ == "__main__":
    main()
