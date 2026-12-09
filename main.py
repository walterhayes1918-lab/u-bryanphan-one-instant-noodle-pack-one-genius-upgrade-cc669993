"""Writes one sentence upgrading a packet of instant noodles."""

import os

UPGRADE = (
    "Blanch the noodles 90 seconds, drain, then toss in the hot pan "
    "with chili crisp, black vinegar, a spoon of peanut butter, scallion "
    "greens and the jammy yolk of a six-minute egg."
)


def serve() -> None:
    # Drained noodles plus a hot pan: the sauce clings instead of pooling.
    bowl = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(bowl, exist_ok=True)
    with open(os.path.join(bowl, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(UPGRADE + "\n")


if __name__ == "__main__":
    serve()
