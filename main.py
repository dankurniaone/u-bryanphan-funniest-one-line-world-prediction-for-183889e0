"""Write the 2030 prediction line for the make.fun bounty."""

import os

LINE = (
    "In 2030, landlord Mr Doyle will livestream deposit refunds and make "
    "tenants explain each stain before he pays; mine opens: "
    "'2026. Curry. Ceiling. I look up before eating.'"
)


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
        except OSError:
            continue


if __name__ == "__main__":
    main()
