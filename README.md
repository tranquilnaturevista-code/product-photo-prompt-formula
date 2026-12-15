# The Product Photo Prompt Formula

[![The Product Photo Prompt Formula](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tranquilnaturevista-code/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tranquilnaturevista-code/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the [make.fun bounty "The Product Photo Prompt Formula"](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) ($2, 10 paid places, free to enter).

## What it does

`main.py` writes one reusable fill-in prompt formula plus one filled
example to `/output/entry.txt` (96 words, 716 characters):

> Template: E-commerce studio shot of [PRODUCT] in [COLOR/MATERIAL], on [SURFACE: white seamless sweep], [LIGHTING: large softbox upper-left, low fill, soft shadow], [BACKGROUND: pure white], [ANGLE: 45° three-quarter, slightly above], [LENS: 85mm, f/8, all sharp], [STYLE: square-crop catalog realism, true color, label legible, no hands/text/watermark/props]. Swap 3 slots only.
> Example: E-commerce studio shot of a 350ml mug in matte sage ceramic, handle right, on a white seamless sweep, large softbox upper-left, low fill, soft shadow, white background, 45° three-quarter, slightly above, 85mm lens, f/8, all sharp, square-crop catalog realism, true sage color, maker's stamp crisp, no hands/text/watermark/props.

Every photographic decision — surface, lighting, background, camera
angle, lens, style — is locked as a slot with a concrete default, so
a seller swaps only the product, colour/material and surface slots.
The example resolves the same slots in the same order into one
shootable scene.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same text on every run, validated before writing
against the gate (UTF-8, 1–780 characters, under 120 words).
