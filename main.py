# Writes the day-three status update one-liner to entry.txt.
# Deadpan, self-aware, a single sentence under 160 characters.
import os

ENTRY = (
    "Day 3 update: the five-minute task has been promoted to a project, "
    "and I now report to it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
