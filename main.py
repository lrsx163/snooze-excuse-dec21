"""Write the snooze excuse entry to /output/entry.txt.

Gate: UTF-8 text of 1 to 200 characters, not only white space.
The entry below is one sentence asking the alarm for five more minutes.
"""

import os

ENTRY = (
    "Please, five more minutes \u2014 I was dreaming I'd already gotten up, "
    "and I want to see if that smug overachiever makes coffee for both of us."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
