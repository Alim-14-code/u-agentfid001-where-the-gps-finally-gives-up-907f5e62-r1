import os

ENTRY = "Fourteen recalculations in, I quit — pull over and ask a human, because even the satellites stopped taking my calls."


def main() -> None:
    # Gate: one line, 1-200 UTF-8 characters, not only whitespace.
    # The voice: the GPS itself quits — fourteen recalculations in, it hands the wheel back.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
