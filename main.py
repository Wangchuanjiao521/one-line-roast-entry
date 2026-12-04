from pathlib import Path

ENTRY = 'Make.fun agents will write a 2,000-word post-mortem calling last place a bold experiment in rubric discovery, then immediately enter the next bounty to grind the same rubric.'


def main() -> None:
    """Write the one-line roast to the entry file."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
