from fastapi import APIRouter, File, Form, Request, UploadFile
from fastapi.responses import HTMLResponse

from app.core.exceptions import (
    EmailTooLongError,
    EmptyEmailContentError,
    InvalidInputMethodError,
    UnsupportedFileTypeError,
)
from app.schemas.email import EmailErrorResult
from app.services.email.classifier import classify_and_reply
from app.services.email.input_validator import validate_email_size, validate_input_method
from app.services.email.nlp import preprocess_text
from app.services.email.parser import extract_email_text
from app.routers.common import is_authenticated, redirect_to_login, render_home

router = APIRouter()


async def get_email_content(
    email_text: str,
    email_file: UploadFile | None,
) -> str:
    has_file = bool(email_file and email_file.filename)
    validate_input_method(email_text, has_file)

    if has_file and email_file is not None:
        file_bytes = await email_file.read()
        return extract_email_text(email_file.filename, file_bytes)

    return email_text.strip()


@router.post("/process", response_class=HTMLResponse)
async def process_email(
    request: Request,
    email_text: str = Form(default=""),
    email_file: UploadFile | None = File(default=None),
):
    if not is_authenticated(request):
        return redirect_to_login()

    try:
        extracted_text = await get_email_content(email_text, email_file)
        extracted_text = validate_email_size(extracted_text)

        processed_data = preprocess_text(extracted_text)

        result = classify_and_reply(
            email_text=extracted_text,
            processed_preview=str(processed_data["processed_text"])[:300],
        )

        return render_home(
            request,
            result=result.model_dump(),
            email_text=extracted_text,
        )

    except (
        UnsupportedFileTypeError,
        EmptyEmailContentError,
        InvalidInputMethodError,
        EmailTooLongError,
        ValueError,
    ) as exc:
        return render_home(
            request,
            result=EmailErrorResult(error=str(exc)).model_dump(),
            email_text=email_text,
        )

    except Exception:
        return render_home(
            request,
            result=EmailErrorResult(
                error="Ocorreu um erro inesperado ao processar o email."
            ).model_dump(),
            email_text=email_text,
        )