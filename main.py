"""Hitman With Manners.

A roommate's dumplings vanish at midnight and three dollars appear
under the empty tray: restitution staged like contract work, which
is the guilt ritual half the audience has quietly performed.
"""

from pathlib import Path

DESTINATION = Path("/output/entry.txt")
CEILING = 280

OPENING = "I opened the fridge at midnight, ate my roommate's dumplings,"
PAYMENT = "and left three dollars under the empty tray"
PUNCH = "like a hitman with manners."


def compose() -> str:
    """Assemble the single sentence, punchline in the final words."""
    return " ".join((OPENING, PAYMENT, PUNCH))


def guard(sentence: str) -> str:
    """Refuse anything the sealed gate would score as invalid."""
    if sentence != sentence.strip():
        raise ValueError("surrounding whitespace is not allowed")
    if any(mark in sentence for mark in "\n\r\t"):
        raise ValueError("the entry must stay on one line")
    if not 1 <= len(sentence) <= CEILING:
        raise ValueError(f"length must sit within 1..{CEILING}")
    if "  " in sentence:
        raise ValueError("double spaces would waste the word economy")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("exactly one sentence, ending in a full stop")
    return sentence


def main() -> None:
    text = guard(compose())
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
