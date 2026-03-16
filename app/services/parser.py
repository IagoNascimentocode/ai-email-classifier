from pathlib import Path
import pdfplumber

from app.core.exceptions import (
    UnsupportedFileTypeError,
    EmptyEmailContentError,
)


def extract_text_from_txt(file_bytes: bytes) -> str:
    return file_bytes.decode("utf-8", errors="ignore").strip()


def extract_text_from_pdf(file_bytes: bytes) -> str:
    temp_path = Path("temp_upload.pdf")
    temp_path.write_bytes(file_bytes)

    text_parts: list[str] = []

    try:
        with pdfplumber.open(temp_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
    finally:
        if temp_path.exists():
            temp_path.unlink()

    return "\n".join(text_parts).strip()


def extract_email_text(filename: str, file_bytes: bytes) -> str:
    ext = Path(filename).suffix.lower()

    if ext == ".txt":
        text = extract_text_from_txt(file_bytes)
    elif ext == ".pdf":
        text = extract_text_from_pdf(file_bytes)
    else:
        raise UnsupportedFileTypeError(
            "Formato não suportado. Envie apenas arquivos .txt ou .pdf."
        )

    if not text.strip():
        raise EmptyEmailContentError(
            "Não foi possível extrair conteúdo do arquivo enviado."
        )

    return text