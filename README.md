# Batch Image Converter (FFmpeg CLI)

A lightweight, interactive command-line utility written in Python that scans a local folder for images, lets you select single or multiple files by index, and converts them in batch using **FFmpeg**—with built-in safeguards against accidental self-overwrites.

---

## Features

* **Interactive Directory Scanning:** Automatically detects supported image files in a target directory and assigns clean numeric indices.
* **Selective Batch Conversion:** Convert a single image or multiple images in one run using comma-separated indices while preserving your selection order.
* **Smart Path Handling:** Automatically strips accidental surrounding quotes (`"` or `'`) and whitespace from pasted paths, and creates missing output directories on the fly.
* **Self-Overwrite Protection:** Appends `_converted` to the output filename if the destination path matches the source file, preventing FFmpeg in-place write errors.

---

## Supported Formats

| Direction | Extensions / Formats |
| :--- | :--- |
| **Input** | `.png`, `.jpg`, `.jpeg`, `.webp`, `.bmp`, `.tiff`, `.tif`, `.gif`, `.ico`, `.avif` |
| **Output** | `png`, `jpg`, `webp`, `bmp`, `tiff`, `ico`, `avif` |

---

## Prerequisites

* **Python 3.x** (uses standard library modules only: `os`, `shutil`, `subprocess` — no third-party packages required).
* **FFmpeg** installed and available in your system **PATH**.
  * *Verify installation:* Run `ffmpeg -version` in your terminal or Command Prompt.

---

## Usage

1. **Launch the script:**
   ```bash
   python tool.py