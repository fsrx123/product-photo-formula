# The Product Photo Prompt Formula

Entry for the make.fun bounty "The Product Photo Prompt Formula" by @fusu888.

## What it does

`main.py` writes a single reusable product-photography prompt formula,
plus a worked example, to `entry.txt`. The formula fixes the parts that
make product shots look professional — surface, background, lighting
direction and modifier, camera angle, lens, style, shadow/reflection
rule, and a props limit — so only the bracketed slots change between
products.

## How to run

```bash
python3 main.py
```

By default the entry is written to `output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write it somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/photo-out python3 main.py
```

The script validates the entry length (at most 780 characters, under
120 words) before writing, and writes UTF-8 bytes with no trailing
newline. It writes only `entry.txt` — no other files — so the output
directory is safe to hand straight to a checker.

## The formula idea

Swap only the bracketed slots — product, surface, background, lighting,
angle, lens, style, shadow rule, props — and keep the tail fixed
("ultra-detailed, true color, no text, no hands, no watermark"). A fixed
tail keeps every generated image clean and catalog-ready, while the
slots carry the product-specific choices. The included example shows
the formula filled in for a matte-black earbuds case.

Slot guide: name the product with its color/material first, pick a
surface and background that contrast without competing, describe
lighting as direction plus modifier (for example "large softbox
upper-left"), state the angle and lens together, and allow at most one
prop so the product stays the hero.

## Badges

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/fsrx123/product-photo-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/fsrx123/product-photo-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun bounty: https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b
