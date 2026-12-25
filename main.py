"""Entry: Santa's Backup Reindeer one-line naming contest.

Chosen by internal brainstorming (see BRAINSTORM.md in the work
folder), then tightened for the judge's economy criterion: Kevin,
Rudolph's backup since 1823, red nose bought, still never called.
Beat the Greg draft (one detail layer) and Plan Bambi (pun the field
will repeat) on wit density and originality.
Writes the one line to /output/entry.txt.
"""
import os

LINE = (
    "Kevin \u2014 Rudolph's backup since 1823, red nose bought, "
    "still never called."
)

DST = "/output/entry.txt"


def main() -> None:
    if not LINE.strip() or not 1 <= len(LINE) <= 160:
        raise SystemExit(f"line is {len(LINE)} characters, gate is 1-160")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {DST} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
