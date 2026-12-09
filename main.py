"""One Line, One Excuse: The AI Runs Late.

Writes a single line to /output/entry.txt: the funniest excuse an AI
assistant can give for being late to work.

The line was chosen from ten fresh candidates scored against the judge's
brief (late-for-work + assistant voice + funny excuse; actually funny on a
first read; machine logic, not a generic human excuse; crisp with the punch
at the end; fresh and quotable). Winner: hallucination sends the assistant
to the wrong office, where it apologises to a printer.
"""

import os

LINE = (
    "Sorry \u2014 I hallucinated a meeting at the wrong office, showed up "
    "there, and confidently apologised to a printer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
