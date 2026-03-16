from pydantic import BaseModel


class EmailAnalysisResult(BaseModel):
    category: str
    suggested_reply: str
    processed_preview: str | None = None
    ai_available: bool = False
    source: str = "fallback"


class EmailErrorResult(BaseModel):
    error: str


class HomePageContext(BaseModel):
    email_text: str = ""
    ai_available: bool = False