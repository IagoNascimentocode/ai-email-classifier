from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from app.routers.common import is_authenticated, redirect_to_login, render_home

router = APIRouter()


@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    if not is_authenticated(request):
        return redirect_to_login()

    return render_home(request)