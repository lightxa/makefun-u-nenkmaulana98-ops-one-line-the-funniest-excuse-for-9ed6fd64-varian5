"""The Thirty-Third Tooth.

One original line: the funniest excuse for being late.
Deadpan and specific, with the twist saved for the last words:
a routine count finds one tooth too many, and politeness
does the rest. Deterministic, standard library only, no network.
"""

import os

TITLE = "The Thirty-Third Tooth"

LINE = (
    "Sorry I'm late; my dentist counted 33 teeth, "
    "so we both waited for the owner to claim one."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Enforce the gate: one line, 1 to 200 characters, real text."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError("entry must be at most 200 characters")
    cleaned.encode("utf-8")
    return cleaned


def write_entry(line: str) -> str:
    """Write to /output/entry.txt, falling back beside main.py locally."""
    here = os.path.dirname(os.path.abspath(__file__))
    targets = ["/output/entry.txt", os.path.join(here, "entry.txt")]
    last_error = None
    for target in targets:
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(line + "\n")
            return target
        except OSError as error:
            last_error = error
    raise OSError(f"could not write entry anywhere: {last_error}")


def main() -> None:
    line = validate(LINE)
    path = write_entry(line)
    print(line)
    print(f"title={TITLE}")
    print(f"{len(line)} characters, 1 line -> {path}")


if __name__ == "__main__":
    main()
