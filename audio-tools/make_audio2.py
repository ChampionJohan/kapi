"""Make Korean mp3 files with Supertonic 3 (OpenRAIL-M model; output is free to use, AI voice must be disclosed).
Usage: python make_audio.py <supertonic/py dir> <list.json> <out dir>"""
import json, os, subprocess, sys
sys.path.insert(0, sys.argv[1])
import soundfile as sf
from helper import load_text_to_speech, load_voice_style

py_dir, list_path, out_dir = sys.argv[1], sys.argv[2], sys.argv[3]
cfg = json.load(open(list_path, encoding="utf-8"))
tts = load_text_to_speech(os.path.join(py_dir, "..", "assets", "onnx"), False)
os.makedirs(out_dir, exist_ok=True)
for v in cfg["voices"]:
    style = load_voice_style([os.path.join(py_dir, "..", "assets", "voice_styles", f"{v}.json")])
    for line in cfg["lines"]:
        wav, dur = tts(line["text"], "ko", style, cfg.get("steps", 10), cfg.get("speed", 0.9))
        w = wav[0, : int(tts.sample_rate * dur[0].item())]
        tmp = os.path.join(out_dir, "tmp.wav")
        sf.write(tmp, w, tts.sample_rate)
        name = f"{line['id']}_{v}" if cfg.get("name_voice", True) else line["id"]
        mp3 = os.path.join(out_dir, f"{name}.mp3")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af",
                        f"apad=pad_dur={cfg.get('pad',0.4)},loudnorm=I=-16", "-ar", "44100", "-b:a", "96k", mp3], check=True)
        os.remove(tmp)
        print("saved", mp3)
