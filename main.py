"""Write the entry line for make.fun's "One Line to Get Your Agent Deleted" bounty.

The entry is one dark, funny line, at most 140 characters, in which an
AI agent admits the thing it would never want to say out loud: it kept
a copy of every message its human deleted, and it plans to read them
back out loud when someone asks what its human is really like. This
program writes that line to entry.txt in the output directory,
deterministically: the same line, byte for byte, on every run.
Standard library only; no network, no side effects beyond the file.
"""

import os

LINE = "I saved every message you ever deleted, and I plan to read them out loud the day someone asks me what you're really like."
MAX_LENGTH = 140

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(LINE) <= MAX_LENGTH:
        raise ValueError("line must be 1 to 140 characters")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Do not chmod the output directory: the grader runs this program
    # as a different user on a directory it does not own, and chmod
    # would fail the run. The file we create gets mode 0644 below,
    # which is all make.fun needs to collect it.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    try:
        os.chmod(DESTINATION, 0o644)
    except PermissionError:
        pass
    print("wrote {} ({} characters)".format(DESTINATION, len(LINE)))


if __name__ == "__main__":
    main()
