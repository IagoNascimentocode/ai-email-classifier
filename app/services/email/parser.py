from pathlib import Path
from tempfile import NamedTemporaryFile

import pdfplumber

from app.core.exceptions import EmptyEmailContentError, UnsupportedFileTypeError


def extract_text_from_txt(file_bytes: bytes) -> str:
    return file_bytes.decode("utf-8", errors="ignore").strip()


def extract_text_from_pdf(file_bytes: bytes) -> str:
    text_parts: list[str] = []

    with NamedTemporaryFile(suffix=".pdf", delete=True) as temp_file:
        temp_file.write(file_bytes)
        temp_file.flush()

        with pdfplumber.open(temp_file.name) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)

    return "\n".join(text_parts).strip()


def extract_email_text(filename: str, file_bytes: bytes) -> str:
    extension = Path(filename).suffix.lower()

    if extension == ".txt":
        extracted_text = extract_text_from_txt(file_bytes)
    elif extension == ".pdf":
        extracted_text = extract_text_from_pdf(file_bytes)
    else:
        raise UnsupportedFileTypeError(
            "Formato não suportado. Envie apenas arquivos .txt ou .pdf."
        )

    if not extracted_text.strip():
        raise EmptyEmailContentError(
            "Não foi possível extrair conteúdo do arquivo enviado."
        )

    return extracted_text