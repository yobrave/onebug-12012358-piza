import json
import os
import sys
from pathlib import Path

LIMIT = 600
SOURCE = Path(__file__).resolve().parent / "entry.txt"


def read_pitch():
    raw = SOURCE.read_text(encoding="utf-8")
    lines = [ln.strip() for ln in raw.splitlines() if ln.strip()]
    return " ".join(lines)


def emit(pitch):
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    target.mkdir(parents=True, exist_ok=True)
    payload = json.dumps({"chars": len(pitch), "limit": LIMIT, "pitch": pitch})
    (target / "verdict.json").write_text(payload, encoding="utf-8")
    (target / "entry.txt").write_text(pitch, encoding="utf-8")
    sys.stdout.write(payload + "\n")
    if not 0 < len(pitch) <= LIMIT:
        raise SystemExit(f"pitch is {len(pitch)} chars, must be 1..{LIMIT}")


if __name__ == "__main__":
    emit(read_pitch())
