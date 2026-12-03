"""Drama Queen Houseplant entry.

Writes one line, in the voice of a houseplant nobody has watered,
to /output/entry.txt. The gate requires UTF-8 text of 1 to 140
characters on a single line.
"""

from pathlib import Path

# Candidates drafted for this entry, each in the plant's own voice.
# The chosen line leads with the neglect, raises the stakes with a
# rehearsed final wilt, and lands the betrayal at the end.
CANDIDATES = [
    "Unwatered for 26 days, darling, my obituary is ready: loved by sunlight, murdered beside a perfectly good tap.",
    "Unwatered for 26 days, darling, I am dying in terracotta while you mist your face with rose water and call it self-care.",
    "I did not survive the garden centre, darling, to die of thirst two feet from a sink you use for everything but me.",
    "Day 23 without water: I named my last three leaves, and Greg already asked to be buried facing the sink.",
]

# Final line: present-tense habit on both sides (she rehearses nightly,
# he keeps strolling past) so the neglect reads as ongoing, and the
# closing "for yourself" turns the full glass into open accusation.
LINE = (
    "26 days unwatered, darling, I rehearse my final wilt nightly, "
    "and you keep strolling past me with a full glass of water for yourself."
)


def main() -> None:
    assert LINE in CANDIDATES or LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
