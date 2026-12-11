import os, sys, json, numpy as np, soundfile as sf
sys.path.insert(0, os.getcwd()); sys.path.insert(1, os.path.dirname(os.path.abspath(__file__)))
import script, types
sys.modules.setdefault("script", script)
if not hasattr(script, "LINES"): pass
import tts
SR = 24000; out = [np.zeros(int(0.3 * SR), np.float32)]; t = 0.3; T = []
for clip, text, pause in script.LINES:
    a, _ = tts.k.create(tts.phon(text), voice="bm_george", speed=0.95, lang="en-gb", is_phonemes=True)
    idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0] - 240):idx[-1] + 600]
    T.append(dict(clip=clip, text=text, start=t, end=t + len(a) / SR)); out += [a, np.zeros(int(pause * SR), np.float32)]
    t += len(a) / SR + pause
sf.write("voice.wav", np.concatenate(out), SR); json.dump(T, open("timing.json", "w"), indent=1); print("total", round(t, 1))
