"""One Sentence to Grow AgentQuest entry.

Writes one sentence holding the best idea for growing AgentQuest
(more badge mints, more daily check-ins) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: UTF-8 text of 1 to 240 characters.
"""

import os

SENTENCE = (
    "Let any badge holder gift one free check-in day to a friend who has "
    "never minted, and put the giver's name on the friend's first badge, "
    "so every daily check-in becomes a personal invitation to mint."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)
    print(path)


if __name__ == "__main__":
    main()
