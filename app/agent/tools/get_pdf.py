import os
from pathlib import Path

from dotenv import load_dotenv

def get_pdf_path() -> Path | str:
    load_dotenv()
    return os.getenv("PDF_PATH")


def get_pdf_text(pdf_path: Path | str) -> list[bytes]:
    with open(pdf_path, "rb") as pdf_file:
        return pdf_file.readlines()

