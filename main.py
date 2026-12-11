"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A single short, warm letter to a friend who has just made their first
crypto mistake: it names how the mistake feels, passes on one honest
lesson worth keeping, and leaves the friend steadier and more willing
to keep going. Python standard library only.

Revision notes: the opening now names the writer's own first loss, so
the empathy is earned rather than asserted; the middle keeps exactly
one lesson; the close adds a line about the friend's own resilience so
the encouragement is about who they are, not just comfort.
"""

import os

LETTER = (
    "Hey — I heard about the trade, and I'm sorry. That sick feeling in your "
    "stomach? I've had it too, the night I watched my first buy fall apart. "
    "Everyone who stays in crypto long enough pays for a lesson like this "
    "once; the money stings, but it doesn't make you foolish.\n\n"
    "Here's the one thing I'd keep: never put in money you can't afford to "
    "watch disappear. I learned that the hard way, and it's the only rule "
    "that's kept me sane since.\n\n"
    "You haven't ruined anything, and you're not the kind of person who quits "
    "at the first bruise. Take a breath, step back for a bit, and when you're "
    "ready, start small and slow. I'm here — and next time, call me before "
    "you hit send."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
