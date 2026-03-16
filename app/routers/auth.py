from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse

from app.core.config import settings
from app.routers.common import (
    is_authenticated,
    redirect_to_home,
    redirect_to_login,
    render_login,
)

router = APIRouter()


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    if is_authenticated(request):
        return redirect_to_home()

    return render_login(request)


@router.post("/login", response_class=HTMLResponse)
async def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
):
    if username == settings.APP_USERNAME and password == settings.APP_PASSWORD:
        request.session["authenticated"] = True
        return redirect_to_home()

    return render_login(request, error="Usuário ou senha inválidos.")


@router.get("/logout")
async def logout(request: Request):
    request.session.clear()
    return redirect_to_login()