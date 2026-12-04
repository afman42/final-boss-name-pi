"""Write a deterministic final-boss name for the make.fun entry."""

import os


def main():
    text = "Grist Messiah"
    try:
        assert 1 <= len(text) <= 60
    except AssertionError:
        while len(text) > 60:
            text = text[:-1]
    assert 1 <= len(text) <= 60
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as entry:
        entry.write(text)


if __name__ == "__main__":
    main()
