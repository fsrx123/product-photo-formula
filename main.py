"""Write the product-photo prompt formula entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    'FORMULA: "[product, color/material] on [surface], [background], '
    '[lighting: direction + modifier], shot at [angle] with [lens]mm lens, '
    '[style], [shadow/reflection rule], [props: none or one], ultra-detailed, '
    'true color, no text, no hands, no watermark." '
    'EXAMPLE: "Matte-black wireless earbuds case on brushed slate, seamless '
    'warm-gray backdrop, large softbox upper-left plus faint rim light '
    'behind-right, 30-degree high three-quarter view, 85mm lens, clean '
    'premium e-commerce style, soft contact shadow only, no props, '
    'ultra-detailed, true color, no text, no hands, no watermark." '
    'Swap only bracketed slots; keep the tail fixed.'
)


def main() -> None:
    if len(ENTRY) > 780:
        raise ValueError(f"entry too long: {len(ENTRY)} chars (limit 780)")
    word_count = len(ENTRY.split())
    if word_count >= 120:
        raise ValueError(f"entry has too many words: {word_count} (limit <120)")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_dir = Path(configured) if configured else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Write raw UTF-8 bytes so there is no trailing newline.
    target.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
