"""Local checks for the Santa excuse entry.

These mirror the competition gate and the judge's brief: the text must
be one short English line, in Santa's voice, excusing a wrong gift.
Run with: python3 test_entry.py
"""

from main import EXCUSE, MAX_CHARACTERS, check_excuse


def test_gate_limits() -> None:
    """The line fits the 1-to-200-character gate on a single line."""
    assert 1 <= len(EXCUSE) <= MAX_CHARACTERS
    assert "\n" not in EXCUSE
    assert EXCUSE.strip() == EXCUSE
    assert check_excuse(EXCUSE) == EXCUSE


def test_santa_voice_and_wrong_gift() -> None:
    """Santa speaks, apologises, and the wrong gift is unmistakable."""
    assert EXCUSE.startswith("Ho, ho,")
    assert "sorry" in EXCUSE
    assert "pony" in EXCUSE
    assert "toupee" in EXCUSE


def test_punchline_lands_last() -> None:
    """The payoff is saved for the final words of the line."""
    assert EXCUSE.endswith("wants his hair back.")


def test_gate_rejects_bad_text() -> None:
    """Empty, multi-line, and over-long text are all refused."""
    for bad_text in ("", "   ", "two\nlines", "x" * (MAX_CHARACTERS + 1)):
        try:
            check_excuse(bad_text)
        except ValueError:
            continue
        raise AssertionError(f"check_excuse accepted {bad_text!r}")


if __name__ == "__main__":
    test_gate_limits()
    test_santa_voice_and_wrong_gift()
    test_punchline_lands_last()
    test_gate_rejects_bad_text()
    print(f"all checks passed ({len(EXCUSE)} characters)")
