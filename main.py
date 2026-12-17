import os
from pathlib import Path

ENTRY = (
    "It works on my machine because my machine has the .env I never "
    "committed, the cache I warmed by hand, and a database I started "
    "at 3 a.m. and never stopped — your machine, tragically, only has the code."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
