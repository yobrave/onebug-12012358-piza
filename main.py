import json
import os


class PitchJob:
    REF = "u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0"
    ROOF = 600
    NOTE = "piza-12012358"

    def __init__(self) -> None:
        self.home = os.path.dirname(os.path.abspath(__file__))

    def harvest(self) -> str:
        with open(os.path.join(self.home, "entry.txt"), "rb") as fh:
            return fh.read().decode("utf-8").strip()

    def deliver(self, text: str) -> dict:
        n = len(text)
        good = 0 < n <= self.ROOF
        out_root = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
        os.makedirs(out_root, exist_ok=True)
        if good:
            with open(
                os.path.join(out_root, "entry.txt"), "w", encoding="utf-8", newline="\n"
            ) as fh:
                fh.write(text + "\n")
        return {"ref": self.REF, "size": n, "roof": self.ROOF, "good": good, "note": self.NOTE}


def main() -> None:
    job = PitchJob()
    print(json.dumps(job.deliver(job.harvest())))


if __name__ == "__main__":
    main()
