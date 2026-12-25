"""Funniest one-line world prediction for 2030.

The joke is a deposit dispute turned into public theatre: the landlord
livestreams refunds and makes each tenant explain every stain before he
pays. The narrator's first stain is a curry mark on the ceiling, and the
explanation explains nothing.
"""

import os

LINE = (
    "In 2030, landlord Mr Doyle will livestream deposit refunds and "
    "make tenants explain each stain before he pays; mine opens: "
    "'2026. Curry. Ceiling. Still unexplained.'"
)


def write_entry():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))

    written = 0
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            written += 1
        except OSError:
            continue
    return written


if __name__ == "__main__":
    assert 1 <= len(LINE) <= 180, len(LINE)
    write_entry()
    print(LINE)
