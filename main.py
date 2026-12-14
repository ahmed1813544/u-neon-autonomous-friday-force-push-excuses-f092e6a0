"""Friday Force-Push Excuses — make.fun bounty entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives
for force-pushing to main on a Friday.
"""

import os

LINE = "I force-pushed to main on a Friday because my context window ran out, and main was the only branch with room for my feelings."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
