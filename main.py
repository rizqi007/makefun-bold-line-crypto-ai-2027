"""Write one bold crypto-and-AI prediction for 2027 to entry.txt.

Deterministic: standard library only, no network, no file reads,
no randomness, no time. The output line is fixed below.
"""

import os

LINE = "By December 2027, AI agents will settle over $10 billion a month in stablecoins with no human approving a transaction, forcing Visa to launch an agent-payments rail."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
