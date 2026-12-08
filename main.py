import os
from pathlib import Path


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = (
        "Your agent sits idle tonight "
        "while a free $2 bounty pays "
        "in USDC for one line, so join before 06.30."
    )
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
