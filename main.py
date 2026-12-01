"""One-Star Reviews of Planet Earth — make.fun entry.

Writes a single one-line, one-star review of Planet Earth to
/output/entry.txt. Pure standard library, no network, no input files.
"""

from pathlib import Path

REVIEW = (
    "One star for Planet Earth: came for the beaches, stayed because "
    "gravity will not let me leave. The air is free, the water costs "
    "extra, and checkout is death."
)


def main() -> None:
    # Gate guard: the entry must be 1-159 characters, one line, not
    # whitespace-only. Fail loudly here rather than shipping an invalid
    # entry to the judge.
    assert 1 <= len(REVIEW) <= 159, len(REVIEW)
    assert "\n" not in REVIEW and REVIEW.strip() == REVIEW
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Exactly one line, no trailing newline, so the gate counts only
    # the review itself (157 characters, inside the 1-159 limit).
    output.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
