"""One-line entry for "One Line, 2027: The Bold Bitcoin and AI Call".

The entry is a single bold, checkable prediction: an AI model trained only
on Bitcoin's blockchain calls the 2027 top within 3%, and BTC peaks at
$500,000 in November. Running this script writes that line, and only that
line, to /output/entry.txt with no trailing newline.
"""

import os

ENTRY = "In 2027, an AI model trained only on Bitcoin's blockchain calls the top within 3% — then BTC peaks at $500,000 in November."


def main():
    assert 1 <= len(ENTRY) <= 180, "entry line must be 1-180 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
