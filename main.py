import os
from pathlib import Path

ENTRY = "06:12 log: Dad said guard the last mince pie till everyone was down, so I put it in the safest place I know: me. I now regret the architecture."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
