"""Letter to Your Future Self: One Crypto Lesson (entry 2).

Writes one short letter to /output/entry.txt: a single moment,
plainly what it cost, and something for the future self to hold on to.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "You kept your seed phrase in a notes app, next to a grocery list, "
    "because the wallet felt safer than a bank. Then the phone died in the "
    "rain, and twelve words you treated like a receipt were the only thing "
    "standing between you and nothing. The coins were never in the app. "
    "They were in those words.\n"
    "\n"
    "Write them on paper. These days mine live on paper, in a drawer only "
    "I open. Hide the paper like it matters \u2014 because it "
    "was everything.\n"
    "\n"
    "\u2014 You"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(f"wrote {path} ({len(LETTER)} chars)")


if __name__ == "__main__":
    main()
