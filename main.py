import os
from pathlib import Path

ENTRY = "I bought at 2:03 a.m., got nine green seconds, and now I won't sell because those were the good years."

def main() -> None:
    # Gate: one sharp sentence, at most 160 characters, plain ASCII.
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.isascii() and "\n" not in ENTRY
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)

if __name__ == "__main__":
    main()
