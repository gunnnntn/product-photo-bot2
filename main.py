#!/usr/bin/env python3
"""Write the make.fun entry text for "The Product Photo Prompt Formula".

The entry is one reusable fill-in studio product-photo prompt formula plus
one filled example. Constraints from the kit rules: under 120 words total
and 1-780 characters.
"""

import os
import stat

ENTRY = (
    "Formula: Studio e-commerce photo of [PRODUCT], centered on seamless "
    "[COLOR] backdrop, three-quarter view, camera 30° above, 85mm lens at "
    "f/8, large softbox 45° left, white fill card right, even lighting, "
    "soft shadow beneath, fills 70% of square frame, sharp label, true "
    "colors, clean minimal style, no hands, props, reflections, or warped "
    "text.\n"
    "Example: Studio e-commerce photo of matte-black earbuds case, "
    "centered on seamless light-gray backdrop, three-quarter view, camera "
    "30° above, 85mm lens at f/8, large softbox 45° left, white fill card "
    "right, even lighting, soft shadow beneath, fills 70% of square "
    "frame, sharp label, true colors, clean minimal style, no hands, "
    "props, reflections, or warped text."
)


def main() -> None:
    words = len(ENTRY.split())
    chars = len(ENTRY)
    assert 1 <= chars <= 780, f"entry must be 1-780 characters, got {chars}"
    assert words < 120, f"entry must be under 120 words, got {words}"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {out_path}: {words} words, {chars} characters")


if __name__ == "__main__":
    main()
