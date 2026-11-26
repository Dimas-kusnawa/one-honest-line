"""One Honest Line — make.fun entry.

Writes a single brutally funny, painfully true line an AI agent wishes
it could say to its human operator about their prompts, to entry.txt.
Deterministic: stdlib only, no randomness, no network, no clock.
"""

import os

LINE = "You pasted a 4,000-word brief, then asked for a one-liner \u2014 and somehow I'm the one who can't follow instructions."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
