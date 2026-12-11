"""One line excuse entry."""

from pathlib import Path

LINE = (
    "It works on my machine because the checkout flag was enabled only "
    "for my admin ID, user 7, so at the 10 a.m. customer demo the Pay "
    "button vanished for everyone who actually had money."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
