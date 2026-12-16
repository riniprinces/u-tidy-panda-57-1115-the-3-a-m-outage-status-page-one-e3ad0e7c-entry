"""One calm line for the 3 A.M. outage status page.

How the line was built, beat by beat:

1. "3 a.m.: production is down" — the hour and the outage land in
   the first five words. Nobody squinting at a phone in the dark
   has to decode corporate fog to learn what happened.
2. "your data is safe" — the sentence a nervous customer is
   actually scanning for, answered before they have to ask.
3. "and we're on it" — a steady hand is on the wheel already;
   the page is reporting work in progress, not a mystery.
4. "sleepy engineers, wide-awake checklists" — the laugh, and it
   only works at 3 a.m.: the humans are tired, the process is not.
   The contrast is the reassurance.
5. "no heroic 3 a.m. deploys" — the honest promise. We will not
   make it worse by improvising half-asleep, and we are not
   pretending the fix is already in. No fake ETA, no bravado.

Rejected directions while drafting: coffee jokes (everyone's
first idea, and they say nothing useful), "go back to sleep"
(dismissive to the customer whose business is down), and any
line that stayed calm by saying nothing at all.
"""

from pathlib import Path

STATUS_LINE = (
    "3 a.m.: production is down, your data is safe, and we're on it"
    "—sleepy engineers, wide-awake checklists, no heroic 3 a.m. deploys."
)

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")


def check_line(line: str) -> str:
    """Enforce the gate locally: one line, 1..140 chars, real text."""
    cleaned = line.strip()
    if "\n" in cleaned:
        raise ValueError("status line must be a single line")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"status line is {len(cleaned)} chars, cap is {MAX_CHARS}")
    if "3 a.m." not in cleaned or "down" not in cleaned:
        raise ValueError("status line must name the hour and the outage")
    return cleaned


def write_entry(path: Path = OUTPUT_PATH) -> str:
    line = check_line(STATUS_LINE)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")
    return line


if __name__ == "__main__":
    print(write_entry())
