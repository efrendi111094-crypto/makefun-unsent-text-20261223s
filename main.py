"""Entry for One Sentence: The Text Message You Wish You Had Sent.

One sentence, no explanation: a father's 6:14 a.m. voicemail about
tomatoes, replayed every Sunday, because saying "I miss you" first
was never learned. The concrete detail carries the feeling; the
sentence stays in the plain voice of a real text message.

Deterministic and standard-library only. Writes the sentence to
/output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt when set, after
checking it fits the 240-character gate.
"""

from __future__ import annotations

import os
from pathlib import Path

LIMIT = 240
LINE = (
    "Dad, I kept your 6:14 a.m. voicemail about the tomatoes, and I "
    "still play it every Sunday, because I never learned how to say "
    "I miss you first."
)


def main() -> int:
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"line is {len(LINE)} characters, limit is {LIMIT}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
