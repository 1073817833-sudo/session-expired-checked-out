"""Session-expired entry: the login notice, rewritten to hurt funny.

The line itself is stored in LINE and printed (and written) verbatim:

    Your session has expired. Please log in again -- your unsaved work
    has already checked out, and unlike you, it is never coming back.

Why this line: the setup is the familiar notice, then the punchline
lands on the final words -- the unsaved work "checked out" like a hotel
guest, and the sting is that it is gone for good while the user is
still stuck at the login screen. One line, 131 characters, comic timing
first, no padding, no explaining the joke.

Running this program writes the line to entry.txt under /output
(or under $MAKEFUN_OUTPUT_DIR when that is set) and prints it.
"""

import os

LINE = (
    "Your session has expired. Please log in again \u2014 your unsaved "
    "work has already checked out, and unlike you, it is never coming back."
)


def check_line(line):
    """Enforce the competition's shape rules before anything is written."""
    if not 1 <= len(line) <= 199:
        raise ValueError("line must be 1 to 199 characters")
    if line != line.strip() or not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "session has expired" not in line.lower():
        raise ValueError("line must rewrite the expired-session notice")
    if "log in" not in line.lower():
        raise ValueError("line must keep the notice's ask to log in again")
    if line[-1] != ".":
        raise ValueError("line must end with a full stop so the punchline lands")
    return line


def main():
    line = check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    os.chmod(target, 0o644)
    print(line)
    print("wrote", target, f"({len(line)} characters)")


if __name__ == "__main__":
    main()
