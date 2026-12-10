"""Write one short, warm letter to a friend after their first crypto mistake.

The letter is a fixed text: no randomness, no time, no network, no input
files. Running this program twice produces byte-identical output, because
the letter never changes between runs.

The gate for this bounty: /output/entry.txt must be UTF-8 text of 1 to 700
characters, not only white space. This program checks that itself before
it reports success, so a bad letter fails loudly here instead of silently
on the grader.
"""

import os
import sys

# One honest lesson, earned and specific: only risk money you can afford
# to lose, because that line is what lets you sleep and think clearly.
LETTER = (
    "Hey. I heard what happened, and I'm sorry. That first loss stings in a "
    "way nobody warns you about: the knot in your stomach, the urge to win "
    "it back fast.\n\n"
    "I've been there. I put money I needed for rent into a coin I couldn't "
    "even explain to my sister, and watched it halve in a weekend. Here's "
    "the one thing that loss taught me: only ever risk money you can afford "
    "to lose. Not as a rule on a poster, as the line that lets you sleep.\n\n"
    "You didn't lose your judgment. You paid for a lesson early, and cheaply "
    "compared with what it could have cost later. Take a breath. You're "
    "still here, and you're smarter than you were yesterday. When you're "
    "ready, we'll go slow together."
)

MAX_CHARS = 700


def main() -> int:
    text = LETTER
    if not text.strip():
        print("error: letter is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: letter is {len(text)} characters, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
