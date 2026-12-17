"""Wi-Fi router confession — second pass by robo, 17 Dec 2026.

The router confesses the nightly dropout is staged. The SSID pun
carries the joke, the device list proves the overload, and the
fridge is the absurd final straw every home network recognises.
"""
import os
from pathlib import Path

LIMIT = 280
LINE = (
    "Every night at the final scene I fake my death, because you named me "
    "'Pretty Fly for a Wi-Fi' and still ask me to carry a 4K movie, "
    "three phones, and a fridge."
)


def validate(text: str) -> str:
    if not text or "\n" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit {LIMIT}")
    if "Pretty Fly" not in text or "fridge" not in text:
        raise ValueError("keep the SSID pun and the fridge")
    return text


def emit(text: str) -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars")
    print(text)


if __name__ == "__main__":
    emit(validate(LINE))
