"""One Egg, One Legendary Breakfast — entry program.

Writes the pre-rendered entry.png shipped in this repository to
/output/entry.png for the make.fun program/v1 grader. Stdlib only:
the grading sandbox is plain python:3.13-slim with no imaging library.
"""

import os
import stat


def main():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR", "/bot")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = os.path.join(bot_dir, "entry.png")
    if not os.path.exists(src):
        # Fallback for local runs outside the sandbox mounts.
        src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    with open(dst, "wb") as f:
        f.write(data)
    # The grader reads /output as a different user: leave the file 0644.
    os.chmod(dst, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
