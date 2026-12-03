# PIL Batch Image OCR

A Python script that scans a folder of images using **Pillow (`PIL`)** and extracts text from each supported image file using **Tesseract OCR** (`pytesseract`).

## Features
- **Batch Folder Processing:** Recursively finds supported image files (`.png`, `.jpg`, `.jpeg`, `.bmp`, `.tif`, `.tiff`, `.webp`) inside `IMAGES_DIR`.
- **Configurable Paths:** Set `IMAGES_DIR` for your image folder and optionally set `TESSERACT_CMD` if Tesseract is not on your system `PATH`.
- **Safe File & Error Handling:** Uses context managers (`with Image.open(...)`) and skips unreadable files with clear status output.

## Prerequisites
1. **Python 3.8+**
2. **Tesseract OCR Engine** installed on your system (Windows installer, `sudo apt install tesseract-ocr`, or `brew install tesseract`).
3. **Python Libraries:**
   ```bash
   pip install Pillow pytesseract
