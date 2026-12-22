"""Entry for the make.fun bounty "Your Houseplant Writes Your Performance Review".

Writes one 149-character line as UTF-8 with a single trailing newline to
/output/entry.txt or $MAKEFUN_OUTPUT_DIR/entry.txt. The line satisfies the
sealed gate of 1-200 characters and contains non-whitespace characters.
"""

import os

LINE = "Annual review: exceeds expectations in apologizing, needs improvement in watering before I yellow, and should stop calling my survival a team effort."


def check_gate(line):
    count = len(line)
    if not 1 <= count <= 200 or line.isspace():
        raise SystemExit(
            f"Gate failed: got {count} characters. Expected 1-200 characters "
            "including at least one non-whitespace character."
        )


def main():
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as file:
        file.write(LINE + "\n")


if __name__ == "__main__":
    main()
