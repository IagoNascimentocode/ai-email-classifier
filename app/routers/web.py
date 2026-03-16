from fastapi import APIRouter, Request, UploadFile, File, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app.core.config import settings
from app.core.exceptions import (
    UnsupportedFileTypeError,
    EmptyEmailContentError,
    InvalidInputMethodError,
    EmailTooLongError,
)
from app.schemas.email import EmailErrorResult
from app.services.ai_client import is_openai_configured
from app.services.classifier import classify_and_reply
from app.services.input_validator import validate_input_method, validate_email_size
from app.services.nlp import preprocess_text
from app.services.parser import extract_email_text

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


def is_authenticated(request: Request) -> bool:
    return bool(request.session.get("authenticated"))


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    if is_authenticated(request):
        return RedirectResponse(url="/", status_code=303)

    return templates.TemplateResponse(
        "login.html",
        {
            "request": request,
            "error": None,
        },
    )


@router.post("/login", response_class=HTMLResponse)
async def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
):
    if username == settings.APP_USERNAME and password == settings.APP_PASSWORD:
        request.session["authenticated"] = True
        return RedirectResponse(url="/", status_code=303)

    return templates.TemplateResponse(
        "login.html",
        {
            "request": request,
            "error": "Usuário ou senha inválidos.",
        },
    )


@router.get("/logout")
async def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/login", status_code=303)


@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    if not is_authenticated(request):
        return RedirectResponse(url="/login", status_code=303)

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "result": None,
            "email_text": "",
            "ai_available": is_openai_configured(),
        },
    )


@router.post("/process", response_class=HTMLResponse)
async def process_email(
    request: Request,
    email_text: str = Form(default=""),
    email_file: UploadFile | None = File(default=None),
):
    if not is_authenticated(request):
        return RedirectResponse(url="/login", status_code=303)

    try:
        has_file = bool(email_file and email_file.filename)
        validate_input_method(email_text, has_file)

        if has_file and email_file is not None:
            file_bytes = await email_file.read()
            extracted_text = extract_email_text(email_file.filename, file_bytes)
        else:
            extracted_text = email_text.strip()

        extracted_text = validate_email_size(extracted_text)
        nlp_result = preprocess_text(extracted_text)

        result = classify_and_reply(
            email_text=extracted_text,
            processed_preview=str(nlp_result["processed_text"])[:300],
        )

        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "result": result.model_dump(),
                "email_text": extracted_text,
                "ai_available": is_openai_configured(),
            },
        )

    except (
        UnsupportedFileTypeError,
        EmptyEmailContentError,
        InvalidInputMethodError,
        EmailTooLongError,
        ValueError,
    ) as exc:
        error_result = EmailErrorResult(error=str(exc))

        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "result": error_result.model_dump(),
                "email_text": email_text,
                "ai_available": is_openai_configured(),
            },
        )

    except Exception:
        error_result = EmailErrorResult(
            error="Ocorreu um erro inesperado ao processar o email."
        )

        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "result": error_result.model_dump(),
                "email_text": email_text,
                "ai_available": is_openai_configured(),
            },
        )