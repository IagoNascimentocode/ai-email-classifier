from fastapi import Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from app.services.ai.ai_client import is_openai_configured

templates = Jinja2Templates(directory="app/templates")


def is_authenticated(request: Request) -> bool:
    return bool(request.session.get("authenticated"))


def redirect_to_login() -> RedirectResponse:
    return RedirectResponse(url="/login", status_code=303)


def redirect_to_home() -> RedirectResponse:
    return RedirectResponse(url="/", status_code=303)


def render_login(request: Request, error: str | None = None):
    return templates.TemplateResponse(
        "login.html",
        {
            "request": request,
            "error": error,
        },
    )


def render_home(
    request: Request,
    result: dict | None = None,
    email_text: str = "",
):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "result": result,
            "email_text": email_text,
            "ai_available": is_openai_configured(),
        },
    )