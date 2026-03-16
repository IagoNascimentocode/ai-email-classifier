from app.schemas.email import EmailAnalysisResult
from app.services.ai_client import (
    classify_email_with_ai,
    suggest_reply_with_ai,
    is_openai_configured,
)
from app.core.exceptions import AIServiceError


PRODUCTIVE_KEYWORDS = [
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
]

STRONG_PRODUCTIVE_KEYWORDS = [
    "preciso",
    "solicito",
    "poderia verificar",
    "aguardo retorno",
    "analisar",
    "validar",
    "enviar",
    "verificar",
]

UNPRODUCTIVE_KEYWORDS = [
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
]


def fallback_classification(text: str) -> str:
    lowered = text.lower()

    if any(word in lowered for word in UNPRODUCTIVE_KEYWORDS):
        if any(word in lowered for word in STRONG_PRODUCTIVE_KEYWORDS):
            return "Produtivo"
        return "Improdutivo"

    if any(word in lowered for word in PRODUCTIVE_KEYWORDS):
        return "Produtivo"

    return "Improdutivo"


def fallback_reply(category: str) -> str:
    if category == "Produtivo":
        return (
            "Olá! Recebemos sua mensagem e sua solicitação já está em análise. "
            "Em breve retornaremos com uma atualização."
        )

    return (
        "Olá! Obrigado pela sua mensagem. "
        "Recebemos seu contato e não há nenhuma ação pendente no momento."
    )


def classify_and_reply(email_text: str, processed_preview: str = "") -> EmailAnalysisResult:
    ai_available = is_openai_configured()

    try:
        category = classify_email_with_ai(email_text)
        suggested_reply = suggest_reply_with_ai(email_text, category)

        return EmailAnalysisResult(
            category=category,
            suggested_reply=suggested_reply,
            processed_preview=processed_preview,
            ai_available=ai_available,
            source="ai",
        )

    except AIServiceError:
        category = fallback_classification(email_text)
        suggested_reply = fallback_reply(category)

        return EmailAnalysisResult(
            category=category,
            suggested_reply=suggested_reply,
            processed_preview=processed_preview,
            ai_available=ai_available,
            source="fallback",
        )