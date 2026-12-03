from pathlib import Path
import shutil
from typing import Optional
from PIL import Image, UnidentifiedImageError
import pytesseract

SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}


def configure_tesseract(tesseract_cmd: Optional[str] = None) -> None:
    """Configure Tesseract OCR executable path from a custom path or system PATH."""
    if tesseract_cmd:
        cmd_path = Path(tesseract_cmd)
        if not cmd_path.exists():
            raise FileNotFoundError(
                f"Tesseract executable not found at '{cmd_path}'. "
                "Update 'TESSERACT_CMD' with your tesseract.exe path or set it to None if on PATH."
            )
        pytesseract.pytesseract.tesseract_cmd = str(cmd_path)
        return

    found_in_path = shutil.which("tesseract")
    if found_in_path:
        pytesseract.pytesseract.tesseract_cmd = found_in_path
    else:
        print(
            "Warning: 'tesseract' was not found on PATH. "
            "Set 'TESSERACT_CMD' to your tesseract.exe path if OCR fails "
            "(e.g., r'C:\\Program Files\\Tesseract-OCR\\tesseract.exe')."
        )


def extract_text_from_folder(
    images_dir: str,
    tesseract_cmd: Optional[str] = None,
    lang: str = "eng",
) -> None:
    """Walk through a folder and extract text from supported image files using Pillow and Tesseract."""
    configure_tesseract(tesseract_cmd)

    folder_path = Path(images_dir)
    if not folder_path.exists() or not folder_path.is_dir():
        raise FileNotFoundError(
            f"Image folder '{folder_path}' was not found. "
            "Update 'IMAGES_DIR' with the path to a folder containing your images."
        )

    matched_files = [
        file_path
        for file_path in sorted(folder_path.rglob("*"))
        if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_EXTENSIONS
    ]

    if not matched_files:
        print(f"No supported image files found in '{folder_path}'. Add images and run again.")
        return

    for file_path in matched_files:
        try:
            with Image.open(file_path) as img:
                text = pytesseract.image_to_string(img, lang=lang)
            print(f"=== {file_path} ===")
            print(text.strip() if text.strip() else "[No text detected]")
        except (UnidentifiedImageError, OSError) as exc:
            print(f"Skipping '{file_path}': {exc}")


if __name__ == "__main__":
    # Replace "your_images_folder" with the path to the folder containing your images.
    IMAGES_DIR = "your_images_folder"

    # Set to None if 'tesseract' is already in system PATH, or set full path to tesseract.exe.
    TESSERACT_CMD: Optional[str] = None

    extract_text_from_folder(
        images_dir=IMAGES_DIR,
        tesseract_cmd=TESSERACT_CMD,
        lang="eng",
    )
