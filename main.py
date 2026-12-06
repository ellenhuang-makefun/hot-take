"""Hot Take: one line on AI coding agents, written to /output/entry.txt."""

import os

PARTS = [
    "In two years, the legacy code ",
    "every team curses will be code ",
    "an agent wrote and no human ever owned.",
]


def build_text():
    return "".join(PARTS)


def main():
    text = build_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
