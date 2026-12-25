"""Local checks for the Santa excuse entry, final iteration.

Mirrors the gate (UTF-8, one line, 1-200 characters) and pins the
winning line so a stray edit cannot silently change the judged
text. Run with: python3 test_entry.py
"""

import importlib.util
import os
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "entry_main", os.path.join(HERE, "main.py"))
entry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(entry)

WINNER = ("Ho ho, sorry: your Elf filed 364 reports of you stealing "
          "fries off other people's plates, so the workshop "
          "reclassified you as a seagull — here's one chip.")


def test_winner_pinned_and_gate():
    assert entry.judge_audit(entry.POOL) == WINNER
    assert len(WINNER) == 154
    assert entry.validate(WINNER) == WINNER
    assert WINNER.endswith("here's one chip.")


def test_pool_and_pairwise():
    assert len(entry.POOL) >= 8
    for line, scores in entry.POOL:
        assert entry.validate(line) == line
        assert len(scores) == 5
    ranking, wins = entry.pairwise(entry.POOL)
    assert wins[ranking[0]] == len(entry.POOL) - 1


def test_gate_rejects():
    for bad in ("", "   ", "two\nlines", "x" * 201):
        try:
            entry.validate(bad)
        except AssertionError:
            continue
        raise AssertionError(f"validate accepted {bad!r}")


def test_writes_exact_line():
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        try:
            assert entry.main() == 0
        finally:
            del os.environ["MAKEFUN_OUTPUT_DIR"]
        with open(os.path.join(tmp, "entry.txt"),
                  encoding="utf-8") as handle:
            assert handle.read() == WINNER


if __name__ == "__main__":
    test_winner_pinned_and_gate()
    test_pool_and_pairwise()
    test_gate_rejects()
    test_writes_exact_line()
    print(f"all checks passed ({len(WINNER)} characters)")
