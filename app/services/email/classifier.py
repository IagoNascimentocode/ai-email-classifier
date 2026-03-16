from app.core.exceptions import AIServiceError
from app.schemas.email import EmailAnalysisResult
from app.services.ai.ai_client import (
    classify_email_with_ai,
    is_openai_configured,
    suggest_reply_with_ai,
)

CATEGORY_PRODUCTIVE = "Produtivo"
CATEGORY_UNPRODUCTIVE = "Improdutivo"
SOURCE_AI = "ai"
SOURCE_FALLBACK = "fallback"

PRODUCTIVE_KEYWORDS = {
    "status",
    "atualização",
    "suporte",
    "erro",
    "problema",
    "ajuda",
    "anexo",
    "documento",
    "retorno",
    "pendência",
    "solicitação",
    "urgente",
    "processo",
    "requisição",
    "sistema",
    "caso",
    "protocolo",
}

STRONG_PRODUCTIVE_KEYWORDS = {
    "preciso",
    "solicito",
    "poderia verificar",
    "aguardo retorno",
    "analisar",
    "validar",
    "enviar",
    "verificar",
}

UNPRODUCTIVE_KEYWORDS = {
    "agradecer",
    "agradecimento",
    "feliz",
    "parabéns",
    "abraços",
    "obrigado",
    "obrigada",
    "bom dia",
    "boa tarde",
    "boa noite",
    "excelente feriado",
    "feliz natal",
}


def _build_result(
    category: str,
    suggested_reply: str,
    processed_preview: str,
    ai_available: bool,
    source: str,
) -> EmailAnalysisResult:
    return EmailAnalysisResult(
        category=category,
        suggested_reply=suggested_reply,
        processed_preview=processed_preview,
        ai_available=ai_available,
        source=source,
    )


def fallback_classification(text: str) -> str:
    lowered = text.lower()

    if any(word in lowered for word in UNPRODUCTIVE_KEYWORDS):
        if any(word in lowered for word in STRONG_PRODUCTIVE_KEYWORDS):
            return CATEGORY_PRODUCTIVE
        return CATEGORY_UNPRODUCTIVE

    if any(word in lowered for word in PRODUCTIVE_KEYWORDS):
        return CATEGORY_PRODUCTIVE

    return CATEGORY_UNPRODUCTIVE


def fallback_reply(category: str) -> str:
    if category == CATEGORY_PRODUCTIVE:
        return (
            "Olá! Recebemos sua mensagem e sua solicitação já está em análise. "
            "Em breve retornaremos com uma atualização."
        )

    return (
        "Olá! Obrigado pela sua mensagem. "
        "Recebemos seu contato e não há nenhuma ação pendente no momento."
    )


def classify_and_reply(
    email_text: str,
    processed_preview: str = "",
) -> EmailAnalysisResult:
    ai_available = is_openai_configured()

    try:
        category = classify_email_with_ai(email_text)
        suggested_reply = suggest_reply_with_ai(email_text, category)

        return _build_result(
            category=category,
            suggested_reply=suggested_reply,
            processed_preview=processed_preview,
            ai_available=ai_available,
            source=SOURCE_AI,
        )

    except AIServiceError as exc:
        print(f"[AI FALLBACK] {exc}")

        category = fallback_classification(email_text)
        suggested_reply = fallback_reply(category)

        return _build_result(
            category=category,
            suggested_reply=suggested_reply,
            processed_preview=processed_preview,
            ai_available=ai_available,
            source=SOURCE_FALLBACK,
        )