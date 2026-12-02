import json
import os
from pathlib import Path

CEILING = 600

def pull_pitch():
    base = Path(__file__).resolve().parent
    blob = (base / "entry.txt").read_bytes()
    return blob.decode("utf-8").strip()

def place(pitch):
    deck = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    deck.mkdir(parents=True, exist_ok=True)
    (deck / "entry.txt").write_text(pitch + "\n", encoding="utf-8")

pitch = pull_pitch()
size = len(pitch)
verdict = "served" if 0 < size <= CEILING else "rejected"
if verdict != "served":
    raise SystemExit("pitch %d chars vs ceiling %d" % (size, CEILING))
place(pitch)
print(json.dumps({"pitch_chars": size, "cap": CEILING, "verdict": verdict, "oven": "piza-r2-1202"}))
