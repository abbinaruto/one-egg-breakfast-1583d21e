#!/usr/bin/env python3
"""One egg, one smart addition: chili crisp does all the work.

The trick is frying the egg *in* the chili crisp instead of spooning
it on afterwards, so the white laces and crisps in the spiced oil
while the yolk stays jammy. One addition, three minutes, and the
breakfast tastes like it came from a restaurant instead of a pan.
"""
import os

LINE = (
    "Fry one egg in foaming chili crisp until the white laces crisp "
    "and the yolk stays jammy, then slide it over hot rice: crunchy, "
    "spicy, rich, done in three minutes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
