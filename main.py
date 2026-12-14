"""The Funniest One-Line Late Excuse.

Angle: the GPS was not lost, it was spiralling. He stayed in the car
to provide emotional support to a voice saying "recalculating".
Gate: /output/entry.txt, UTF-8, 1-160 characters, not only whitespace.
Revised: "support it emotionally" lands harder than any traffic detail.
"""

import os

TEXT = "Sorry I'm late: my GPS said 'recalculating' so many times I assumed it was having a crisis and stayed to support it emotionally."


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
