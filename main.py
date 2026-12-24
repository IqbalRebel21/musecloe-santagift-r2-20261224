"""Santa's funniest excuse for the wrong gift.

The program writes one short English line to /output/entry.txt, which is
the file the make.fun harness reads and passes to the judge. The gate
accepts UTF-8 text of 1 to 200 characters, so the line is kept well
under that limit and on a single line.
"""

from pathlib import Path

# Santa's excuse: a pair of eggnog-fogged glasses turned a wished-for
# pony into a toupee, and the real owner wants his hair back. The joke
# is told in Santa's own flustered voice and pays off in the last words.
EXCUSE = (
    "Ho, ho, sorry, kiddo — eggnog fogged my glasses and 'pony' looked "
    "like 'toupee,' so please stop feeding it carrots; Uncle Frank "
    "wants his hair back."
)

OUTPUT_PATH = Path("/output/entry.txt")

# The competition gate: UTF-8 text of 1 to 200 characters, not only
# white space. The excuse is also meant to be a single line.
MAX_CHARACTERS = 200


def check_excuse(text: str) -> str:
    """Return the excuse unchanged, or raise if it would fail the gate."""
    if not text.strip():
        raise ValueError("the excuse must not be empty")
    if "\n" in text:
        raise ValueError("the excuse must be one single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"the excuse is {len(text)} characters, over the "
            f"{MAX_CHARACTERS}-character limit"
        )
    return text


def main() -> None:
    """Validate the excuse, then write it to the harness output file."""
    line = check_excuse(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
