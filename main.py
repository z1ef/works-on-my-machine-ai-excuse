import os
from pathlib import Path

ENTRY = (
    "I patched the auth library inside node_modules by hand back in March "
    "and never told package.json, so the README says 'works on my "
    "machine' — anything longer would be a signed confession."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
