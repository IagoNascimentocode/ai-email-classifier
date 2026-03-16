from app.core.config import settings
from app.core.exceptions import InvalidInputMethodError, EmailTooLongError


def validate_input_method(email_text: str, has_file: bool) -> None:
    has_text = bool(email_text.strip())

    if has_text and has_file:
        raise InvalidInputMethodError(
            "Use apenas um método por vez: cole o texto ou envie um arquivo."
        )

    if not has_text and not has_file:
        raise InvalidInputMethodError(
            "Informe um texto ou envie um arquivo .txt/.pdf."
        )


def validate_email_size(text: str) -> str:
    if len(text) > settings.MAX_EMAIL_CHARS:
        raise EmailTooLongError(
            f"O email excede o limite permitido de {settings.MAX_EMAIL_CHARS} caracteres."
        )
    return text