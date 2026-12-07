# One Line, No Mercy: Roast Your Codebase - a sharp roast of your own code.
# Twelve layers of abstraction, and nobody knows where the password lives.
import os

TEXT = "My codebase has 12 layers of abstraction and not one of them knows where the database password lives."
LIMIT = 180


def entry():
    text = TEXT.strip()
    assert text, "entry must not be empty"
    assert len(text) <= LIMIT, "entry exceeds the character limit"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
