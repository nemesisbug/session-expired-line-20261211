import os
from pathlib import Path

TEXT = "Notice: your session has expired. Your message was saved, briefly—then shown out with your dignity, your draft, and the one sentence you actually meant."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
