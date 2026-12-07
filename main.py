"""One Line, One Excuse - make.fun entry.

Board: One Line, One Excuse
Slug: u-gendhis-one-line-one-excuse-cf344000

The brief asks for a single sentence, at most 200 characters, excusing a
game studio that has delayed its biggest game yet again - funny and
believable in one breath. The excuse here blames one named scene: a
playtester beat the final boss in nine minutes with nothing but the
fishing rod. The reversal sits in the final clause, where the studio's
fix is not to nerf the rod but to promote fishing into the combat system,
which the designers now have to balance, reluctantly, around the rod.
"""

import os

ENTRY_TEXT = "We delayed the launch again because our playtester beat the final boss in nine minutes using only the fishing rod, so now fishing is the combat system."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
