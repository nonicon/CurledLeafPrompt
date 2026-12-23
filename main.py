"""CurledLeafPrompt: one reusable image prompt, one forced visual detail.

The entry is a two-line text. Line one is an image-generation prompt that
can be pointed at any subject: it fixes only the camera height, the
composition, and the light, none of which depends on what the subject is.
It forces exactly one concrete detail, a curled brown leaf in the near
foreground, which can believably appear beside a person, an animal, a
product, a building, or a landscape, and which gives the picture depth,
scale, a season, and one lived-in imperfection. Line two names it plainly.

The whole text stays within 140 characters, so it satisfies both the
prompt-length rule and the entry gate. No generic quality words are used;
the picture is specified with concrete nouns instead.
"""

import os

PROMPT = (
    "Eye-level photo of [any subject] off-center in warm late side "
    "light, one curled brown leaf in the near foreground"
)
DETAIL = "One curled brown leaf"
ENTRY = PROMPT + "\n" + DETAIL

# Generic quality words the brief asks entries to avoid.
BANNED = ("beautiful", "stunning", "realistic", "highly detailed", "8k",
          "masterpiece")


def check(entry: str) -> None:
    """Fail loudly if the entry ever drifts outside the brief."""
    lines = entry.split("\n")
    assert len(lines) == 2, "entry must be exactly two lines"
    assert len(lines[0]) <= 140, "prompt line exceeds 140 characters"
    assert 1 <= len(entry) <= 140, "whole entry must fit the 140 gate"
    assert entry.strip(), "entry must not be only white space"
    lowered = entry.lower()
    for word in BANNED:
        assert word not in lowered, f"generic quality word present: {word}"
    assert "curled brown leaf" in lines[0].lower()
    assert "curled brown leaf" in lines[1].lower()


def main() -> None:
    check(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
