"""The funniest 2030 prediction in one line.

Writes a single funny, realistic, wholesome one-line prediction about
the world in 2030 to /output/entry.txt (max 160 characters).
"""

import os

LINE = (
    "By 2030, drones will deliver your groceries before you finish "
    "ordering them \u2014 and still ring the doorbell twice, just to feel useful."
)

def main():
    line = LINE.strip()
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 160, f"line must be 1-160 chars, got {len(line)}"
    assert line.strip(), "line must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)}-char line to /output/entry.txt")

if __name__ == "__main__":
    main()
