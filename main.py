import os
import sys

ENTRY = (
    "I made it 16 characters after my ex Dina guessed 'mochi2019'; "
    "now Dina's blocked, Mochi's innocent, and I'm the only one locked out."
)


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
