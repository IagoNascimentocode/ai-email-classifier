from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from app.core.config import settings
from app.routers.web import router as web_router


def create_app() -> FastAPI:
    app = FastAPI(title=settings.APP_NAME)

    app.add_middleware(
        SessionMiddleware,
        secret_key=settings.SECRET_KEY,
    )

    app.mount("/static", StaticFiles(directory="app/static"), name="static")
    app.include_router(web_router)

    return app


app = create_app()