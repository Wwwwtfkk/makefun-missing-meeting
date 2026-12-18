"""The Funniest Excuse for Missing a Meeting entry: writes one excuse."""
from pathlib import Path

LINE = (
    "I prepared so thoroughly for the meeting that I held it alone, "
    "reached consensus, and adjourned."
)


def main() -> int:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
