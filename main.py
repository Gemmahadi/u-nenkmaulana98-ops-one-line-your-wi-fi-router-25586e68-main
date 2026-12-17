"""Wi-Fi router confession: one line, robo, 17 Dec 2026."""
import os
from pathlib import Path

LINE = (
    "Every night at the final scene I fake my death, because you named me "
    "'Pretty Fly for a Wi-Fi' and still ask me to carry a 4K movie, "
    "three phones, and a fridge."
)
MAX_CHARS = 280


def check_gate(line):
    if not line.strip() or "\n" in line or len(line) > MAX_CHARS:
        raise ValueError(f"gate fail: {len(line)} chars")
    return line


def main():
    line = check_gate(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars")
    print(line)


if __name__ == "__main__":
    main()
