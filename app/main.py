from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from app.core.config import settings
from app.routers.auth import router as auth_router
from app.routers.pages import router as pages_router
from app.routers.process import router as process_router


def create_app() -> FastAPI:
    app = FastAPI(title=settings.APP_NAME)

    app.add_middleware(
        SessionMiddleware,
        secret_key=settings.SECRET_KEY,
    )

    app.mount("/static", StaticFiles(directory="app/static"), name="static")

    app.include_router(auth_router)
    app.include_router(pages_router)
    app.include_router(process_router)

    return app


app = create_app()