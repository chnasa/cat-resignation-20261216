"""The Cat's One-Line Resignation Letter: one formal line, filed at dawn."""

from pathlib import Path

# The resignation, in the cat's own formal register: nine years of
# unanswered 6 a.m. yowling, then the litter box becomes management's
# performance review. 22 words, inside the 25-word / 200-character gate.
ENTRY = (
    "Dear Management, after nine years of unanswered 6 a.m. yowling, "
    "I resign effective today; henceforth, the litter box is your "
    "performance review."
)


def validate(entry: str) -> None:
    words = entry.split()
    assert 1 <= len(words) <= 25, f"{len(words)} words, gate is at most 25"
    assert 1 <= len(entry) <= 200, f"{len(entry)} chars, gate is 1-200"
    assert "\n" not in entry, "must be a single line"
    assert entry.strip(), "entry must not be only whitespace"
    for term in ("resign", "yowling", "litter box", "performance review"):
        assert term in entry, f"missing {term!r}"


def main() -> None:
    validate(ENTRY)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        local = Path("output/entry.txt")
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars, {len(ENTRY.split())} words]")


if __name__ == "__main__":
    main()
