"""Write a short letter to a friend after their first crypto mistake."""

import os
from pathlib import Path

LETTER = (
    "Hey. I know that hollow feeling after the screen confirms it — like "
    "everyone else got a manual and you missed a page. I made my first "
    "mistake trying to win back, in one night, what I'd just lost, and that "
    "second decision hurt worse than the first. So here's the only lesson "
    "I'd keep: never make the next move while you're still trying to undo "
    "the shame of the last one. Sleep on it. The money matters, but it "
    "doesn't get to name you. You made a beginner's mistake, not a final "
    "one, and I'm still right here."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
