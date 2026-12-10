"""The Printer Excuse Open: one excuse line for a printer that dies on a deadline.

Candidates weighed against the judge brief (excuse for the worst-moment
failure first, then a real laugh, one spoken line, freshness over stock
paper-jam/toner/error-code lines, and a blurted human voice):
- a test-pages line about refusing to be named on anything due soon;
- a lunch-menu line about unionizing against a deadline;
- a sensed-a-deadline line demanding weekends off and a lawyer;
- an emotional-leave line for documents that suddenly matter;
- a draws-the-line line at a one-page deadline.
The lunch-menu contrast is the most specific and vivid: the machine plainly
can print, it just chose this document, at this moment, to refuse.
"""

import os

ENTRY = (
    "It printed 200 test pages happily — it just refuses to put its "
    "name on anything due in ten minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
