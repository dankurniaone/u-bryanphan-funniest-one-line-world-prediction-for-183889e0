import os
from pathlib import Path

LINE = "By 2030, Mum's doorbell won't let me in for Sunday lunch until I return the Tupperware from 2026; in Dad's voice: 'Tupperware first.'"


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(Path(out_dir) / "entry.txt")
    targets.append(Path("/output/entry.txt"))
    targets.append(Path("output/entry.txt"))
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
