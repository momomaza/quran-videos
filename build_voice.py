"""Assemble voice.wav + timing.json from per-line narration files voice/NN.* (any format ffmpeg reads)."""
import json, subprocess, glob, sys, os, numpy as np, soundfile as sf
sys.path.insert(0, os.getcwd())
from script import LINES
SR = 24000
def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
out = [np.zeros(int(0.6 * SR), np.float32)]; t = 0.6; timing = []
for i, ln in enumerate(LINES):
    slide, text, pause = ln[:3]
    f = sorted(glob.glob(f"voice/{i:02d}.*"))[0]
    a = load(f); idx = np.where(np.abs(a) > 0.012)[0]; a = a[max(0, idx[0] - 240):idx[-1] + 1200]
    timing.append(dict(slide=slide, text=text, start=t, end=t + len(a) / SR))
    out += [a, np.zeros(int(pause * SR), np.float32)]; t += len(a) / SR + pause
v = np.concatenate(out); v = v / max(1e-6, np.abs(v).max()) * 0.95
sf.write("voice.wav", v, SR); json.dump(timing, open("timing.json", "w"), indent=1); print("total", round(t, 1))
