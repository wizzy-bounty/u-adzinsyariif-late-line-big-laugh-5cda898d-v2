import os
from pathlib import Path

TEXT = "Sorry I'm late; a salesman asked for one minute, and his minute had a PowerPoint."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir.joinpath("entry.txt")
    entry_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
