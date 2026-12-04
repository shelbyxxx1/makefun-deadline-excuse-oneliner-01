import os
from pathlib import Path


ENTRY = (
    "I hallucinated a second developer named Gary who was definitely handling this, "
    "and Gary has just hallucinated a third."
)

def main() -> None:
    """Write the excuse: one final period, one sentence, 19 words (under 30)."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
