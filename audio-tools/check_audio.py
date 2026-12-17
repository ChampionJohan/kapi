"""Write what Whisper hears in each mp3 of a folder, to check pronunciation.
Usage: python check_audio.py <folder> <model>"""
import os, sys, whisper
folder, size = sys.argv[1], sys.argv[2]
m = whisper.load_model(size)
rows = []
for f in sorted(os.listdir(folder)):
    if f.endswith(".mp3"):
        r = m.transcribe(os.path.join(folder, f), language="ko", temperature=0, fp16=False)
        rows.append(f"{f}\t{r['text'].strip()}")
        print(rows[-1], flush=True)
open(os.path.join(folder, f"heard_{size}.tsv"), "w", encoding="utf-8").write("\n".join(rows) + "\n")
