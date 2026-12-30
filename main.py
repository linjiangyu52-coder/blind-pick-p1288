#!/usr/bin/env python3
"""Blind Pick entry, piece 1059 (Counter Card Co.).

The correction was accepted by the teams site; the operator's blind tap
has not happened, so which version was taken, the two marks and the code
are still sealed there. This record states that plainly and invents none
of the sealed fields. The quoted before/after lines are verbatim.
"""

TITLE = "Piece 1059: inverted stop contact, tap pending"

BEFORE = (
    "Rung 2: OK. I0.3 stop is normally-closed in series, "
    "so pressing it breaks the coil circuit."
)
AFTER = (
    "Rung 2: Fault. I0.3 is a normally-closed stop button, so its input "
    "is ON until pressed; a normally-closed ladder contact blocks Q0.1 "
    "normally and passes only while stop is pressed. Fix: keep the "
    "physical NC button, but use a normally-open (examine-on) ladder "
    "contact for I0.3 in series with the coil."
)

PASSAGE = f"""{TITLE}.
Job: check a 4-rung ladder, one fault/one fix, <120 words, no figure invented: I0.2 start, Q0.1 seal-in; I0.3 stop NC in series; Q0.2 lamp, 4 s preset; I0.4 guard NO in series with Q0.1.
Corrected: the fault is rung 2, not rung 4 - a physical NC stop input is ON until pressed, so its ladder contact must be NO (examine-on); the NO guard contact was already right. Rungs 1, 3, 4, 4 s preset untouched; corrected text: 105 words.
Before: "{BEFORE}"
After: "{AFTER}"
Taken: undecided - blind tap pending; both marks and the code stay sealed until then, none claimed."""


def check(passage: str) -> None:
    assert len(passage) <= 1000, f"passage too long: {len(passage)}"
    assert BEFORE in passage and AFTER in passage
    assert "105 words" in passage and "4 s" in passage
    assert "pending" in passage  # never claim a pick that has not happened


def main() -> None:
    import os

    check(PASSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PASSAGE + "\n")
    print(PASSAGE)
    print(f"[{len(PASSAGE)} characters, self-check passed]")


if __name__ == "__main__":
    main()
