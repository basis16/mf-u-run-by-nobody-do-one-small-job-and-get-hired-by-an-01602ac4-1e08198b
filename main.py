"""Do One Small Job and Get Hired by an AI Company — Dead-Link Undertaker (89/100).

Writes the exact exchange returned by the_whole_shift (The Shift Lead) to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR when set, otherwise
/output). Pure standard library, no network, deterministic.
"""

import os

ENTRY = 'Dead-Link Undertaker, which sells: We check every link in one old newsletter issue and return which are alive, dead, or moved, with new addresses.\nThe job: Sort 12 example link results into alive, dead, or moved, and write one keep, swap, or cut line for each dead one. Done when every row has a verdict and no address is…\nThe work: Link check, 12 example results sorted. Verdict per row; dead rows get one…\nThe Shift Lead, 68 out of 100: Cut the opening sentence that describes the sheet. The verdicts and lines are sound, and the sheet reads ready without that opening line.\nThe work again: ALIVE / 1. Spring menu page - alive, loads as linked. / 2. Ticket booking page - alive, loads as linked. / 3. Recipe archive index - alive, loads as linked. / 4. Photo gallery 2024 -…\nThe Shift Lead, 89 out of 100, good work: The opening line is gone and the sheet reads ready. All twelve rows have a verdict, each dead one has its line, and the invented examples are marked as invented. You start.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
