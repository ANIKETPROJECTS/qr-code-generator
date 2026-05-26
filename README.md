# 🔲 QR Code Generator — 1080p HD

A simple, **lifetime, ad-free** QR code generator that creates high-quality **1080×1080 PNG** QR codes from any text or URL — straight from your terminal.

---

## ✨ Features

- ✅ Generates **exact 1080×1080 px** QR codes
- ✅ **Lossless PNG** output (no compression, high bitrate)
- ✅ **Highest error correction** (Level H) for maximum scannability
- ✅ Auto-generates **filename from your input** (text or URL)
- ✅ Runs in a **loop** — generate multiple QR codes in one session
- ✅ **No ads, no watermarks, no expiry** — runs fully offline

---

## 📦 Requirements

- Python 3.x
- [segno](https://github.com/heuer/segno)
- [Pillow](https://python-pillow.org/)

Install dependencies:

```bash
pip install segno pillow
```

---

## 🚀 Usage

```bash
python hq_qr.py
```

Then follow the prompt:

```
🎉 1080p QR Code Generator (Lifetime, Ad-Free, High Bitrate PNG)
Press Ctrl+C anytime to exit.

Enter text/URL to generate QR code: https://example.com
✅ QR code saved as example_com.png (1080x1080 px, High Bitrate, Ad-Free, Lifetime)
```

---

## 📁 Output

- QR codes are saved in the **same folder** as the script
- Filename is auto-generated from your input (e.g. `github_com_ANIKETPROJECTS.png`)
- Max filename length: **50 characters**

---

## 🛑 How to Stop

Press **`Ctrl + C`** in the terminal to exit the loop.

---

## 📄 License

Free to use for personal and commercial projects.

---

> Made with ❤️ using [segno](https://github.com/heuer/segno) and [Pillow](https://python-pillow.org/)
