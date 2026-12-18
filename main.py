"""One reply that ends any group-chat argument: typing next costs dinner."""
import os
import sys
REPLY = (
    "New rule: whoever types next hosts dinner, pays for everyone, and "
    "reads this thread aloud. Peace in 3... 2..."
)
MAX_WORDS = 25
MAX_CHARS = 280


def verify(reply: str) -> None:
    if len(reply.split()) > MAX_WORDS:
        raise ValueError("the peace treaty must fit in 25 words")
    if len(reply) + 1 > MAX_CHARS:
        raise ValueError("reply outgrew the 280-character gate")
    if "whoever types next" not in reply:
        raise ValueError("the deterrent is the whole mechanism")
    if "\n" in reply:
        raise ValueError("one message ends it; a second restarts it")


def main() -> int:
    verify(REPLY)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(REPLY + "\n")
    print(REPLY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
