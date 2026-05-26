#!/usr/bin/env python3
"""
qr_generator_1080p.py — Lifetime, ad-free QR generator

- Generates PNG QR codes in EXACT 1080x1080 resolution
- High-bitrate PNG (no compression)
- Saves file using the entered text/URL as the filename
- Runs in a loop until stopped (Ctrl+C)
"""

import segno
from pathlib import Path
from PIL import Image
import re

def sanitize_filename(text: str) -> str:
    """Turn input text/URL into a safe filename."""
    # Remove protocol
    text = re.sub(r'^https?://', '', text)
    # Replace non-alphanumeric characters with underscores
    text = re.sub(r'[^a-zA-Z0-9._-]', '_', text)
    # Limit filename length
    return text[:50] + ".png"

def main():
    print("🎉 1080p QR Code Generator (Lifetime, Ad-Free, High Bitrate PNG)")
    print("Press Ctrl+C anytime to exit.\n")

    while True:
        text = input("Enter text/URL to generate QR code: ").strip()
        if not text:
            print("⚠️ Empty input, please enter something.\n")
            continue

        # Generate filename from text
        filename = sanitize_filename(text)
        out_path = Path(filename)

        # Generate QR with highest error correction
        qr = segno.make(text, error='H')

        # Save temporary PNG at large scale
        tmp_path = Path("tmp_qr.png")
        qr.save(tmp_path, kind='png', scale=20, border=4, dark='black', light='white')

        # Open in Pillow
        img = Image.open(tmp_path).convert("RGB")

        # Resize to exact 1080x1080
        img = img.resize((1080, 1080), Image.LANCZOS)

        # Save as high-bitrate, lossless PNG
        img.save(out_path, format="PNG", compress_level=0)

        tmp_path.unlink(missing_ok=True)  # delete temp file

        print(f"✅ QR code saved as {out_path.absolute()} "
              f"(1080x1080 px, High Bitrate, Ad-Free, Lifetime)\n")

if __name__ == "__main__":
    main()
