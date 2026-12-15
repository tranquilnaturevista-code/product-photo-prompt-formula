#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes one reusable fill-in image prompt template plus one filled
example to /output/entry.txt (or $OUTPUT_DIR/entry.txt). The text is
fixed and validated against the gate before writing: UTF-8,
1-780 characters, under 120 words, not only whitespace.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Final formula, tightened after counting words/characters: every
# photographic decision (surface, lighting, background, angle, lens,
# style) is a locked slot with a concrete default, so a seller swaps
# only the product, colour/material and surface slots; the example
# resolves the same slots in the same order into one shootable scene
# (350ml matte sage mug, handle right). E-commerce constraints are
# baked into STYLE: true color, legible label, no hands/text/
# watermark/props.
ENTRY = (
    "Template: E-commerce studio shot of [PRODUCT] in "
    "[COLOR/MATERIAL], on [SURFACE: white seamless sweep], "
    "[LIGHTING: large softbox upper-left, low fill, soft shadow], "
    "[BACKGROUND: pure white], [ANGLE: 45° three-quarter, slightly "
    "above], [LENS: 85mm, f/8, all sharp], [STYLE: square-crop "
    "catalog realism, true color, label legible, no "
    "hands/text/watermark/props]. Swap 3 slots only.\n"
    "Example: E-commerce studio shot of a 350ml mug in matte sage "
    "ceramic, handle right, on a white seamless sweep, large "
    "softbox upper-left, low fill, soft shadow, white background, "
    "45° three-quarter, slightly above, 85mm lens, f/8, all sharp, "
    "square-crop catalog realism, true sage color, maker's stamp "
    "crisp, no hands/text/watermark/props."
)


def check(text: str) -> list[str]:
    problems = []
    if not text.strip():
        problems.append("empty or only whitespace")
    if not 1 <= len(text) <= 780:
        problems.append(f"length {len(text)} outside 1-780")
    if len(text.split()) >= 120:
        problems.append(f"{len(text.split())} words, must be under 120")
    if not text.startswith("Template:") or "\nExample:" not in text:
        problems.append("needs Template: then Example: labels")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not valid UTF-8")
    return problems


def main() -> int:
    problems = check(ENTRY)
    if problems:
        for problem in problems:
            print(f"gate: {problem}", file=sys.stderr)
        return 1
    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    saved = target.read_text(encoding="utf-8")
    if saved != ENTRY or check(saved):
        print("gate: written entry does not match", file=sys.stderr)
        return 1
    print(f"wrote {target}: {len(saved)} characters, "
          f"{len(saved.split())} words, "
          f"{len(saved.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
