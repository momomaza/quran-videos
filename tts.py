import json, re, sys, os, numpy as np, soundfile as sf
sys.path.insert(0, os.getcwd())
from kokoro_onnx import Kokoro
from script import LINES
k = Kokoro(os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "kokoro-v1.0.onnx"), os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "voices-v1.0.bin"))
PH = {"allah's": "ɐllˈɑːhz", "allah": "ɐllˈɑːh", "bismillah": "bɪsmɪllˈɑːh", "quran's": "kʊɹˈɑːnz", "quran": "kʊɹˈɑːn",
      "surahs": "sˈʊəɹəz", "surah": "sˈʊəɹə", "shaytan": "ʃaɪtˈɑːn", "sheba": "ʃˈiːbə",
      "alhamdulillah": "ˌalhˈamdʊlɪllˌɑːh", "rabb": "ɹˈab", "shaqiq": "ʃakˈiːk", "ibrahim": "ɪbɹɑːhˈiːm",
      "al-alamin": "alˌɑːlamˈiːn", "bismillah": "bɪsmɪllˈɑːh"}
try:
    from script import PH as _PH; PH.update(_PH)
except ImportError: pass
pat = re.compile(r"\b(" + "|".join(sorted(map(re.escape, PH), key=len, reverse=True)) + r")\b", re.I)
def phon(text):
    out = []; last = 0
    for m in pat.finditer(text):
        seg = text[last:m.start()]
        if seg.strip(): out.append(k.tokenizer.phonemize(seg, "en-gb"))
        out.append(PH[m.group(0).lower()]); last = m.end()
    seg = text[last:]
    if seg.strip(): out.append(k.tokenizer.phonemize(seg, "en-gb"))
    return re.sub(r"\s+", " ", " ".join(out)).replace(" ,", ",").replace(" .", ".").strip()
if __name__ == "__main__":
    VOICE = sys.argv[1] if len(sys.argv) > 1 else "bm_george"
    SPEED = float(sys.argv[2]) if len(sys.argv) > 2 else 0.95
    sr = 24000; out = [np.zeros(int(0.6 * sr), np.float32)]; t = 0.6; timing = []
    for ln in LINES:
        slide, text, pause = ln[:3]
        a, sr = k.create(phon(text), voice=VOICE, speed=SPEED, lang="en-gb", is_phonemes=True)
        idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0] - 240):idx[-1] + 600]
        timing.append(dict(slide=slide, text=text, start=t, end=t + len(a) / sr))
        out += [a, np.zeros(int(pause * sr), np.float32)]; t += len(a) / sr + pause
    sf.write("voice.wav", np.concatenate(out), sr)
    json.dump(timing, open("timing.json", "w"), indent=1)
    print("total", round(t, 1), "s")
