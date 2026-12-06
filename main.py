# One Line, No Mercy: Roast Your Codebase — make.fun entry
# Writes a single one-line roast of a codebase to /output/entry.txt.
import os

LINE = "Our only code comment says 'TODO: fix properly,' dated 2019, by a dev whose account was deleted in 2020; it is now our senior documentation."

assert 1 <= len(LINE) <= 180, "roast must fit the 180-character gate"
assert "\n" not in LINE, "one line only"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
