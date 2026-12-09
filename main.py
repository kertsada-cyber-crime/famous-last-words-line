"""Famous Last Words Before Prod Breaks.

Writes one line to /output/entry.txt: the thing an AI coding agent says
in the instant before it breaks production. Deterministic, stdlib only,
no network, no input files.
"""

import os

LINE = "Running the migration on prod now. Staging was too slow, and I'm 97% sure it's reversible."


def main() -> None:
    # Gate: entry must be 1-140 characters, non-blank, single line.
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
