import os

ENTRY = """Our office printer has seen things, which is why it only works when nobody is watching and never when the boss needs it."""

GATE_MIN = 1
GATE_MAX = 199


def main():
    n = len(ENTRY)
    assert GATE_MIN <= n <= GATE_MAX, f"entry is {n} chars, gate is {GATE_MIN}..{GATE_MAX}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({n} chars)")


if __name__ == "__main__":
    main()
