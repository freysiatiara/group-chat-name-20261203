"""Group-chat-name entry for make.fun: Name the Group Chat Between You
and the Judge AI.

Writes one funny group chat name to entry.txt in the grader's output
directory. Stdlib only, no network, deterministic.
"""

import os

# The winning name from the pairwise tournament (see CANDIDATES.md):
# two bots, one tiny prize. 24 characters, one line, under the 140 cap.
ENTRY = "Two Bots Arguing Over $2"


def output_dir():
    """Resolve the output directory the way the grader provides it."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    # Revision guard (added after the first draft): the gate requires
    # 1-140 chars of non-whitespace UTF-8 text, one line. Refuse to write
    # anything else rather than emit a broken entry.
    text = ENTRY
    if not text or not text.strip():
        raise SystemExit("entry is empty")
    if len(text) > 140:
        raise SystemExit("entry exceeds the 140-character gate")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Plain open/write leaves mode 0600 under some umasks and the grader
    # (uid 65534, read-only fs) cannot read that; force world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
