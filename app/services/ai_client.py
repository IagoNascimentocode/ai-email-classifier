from openai import OpenAI

from app.core.config import settings
from app.core.exceptions import AIServiceError


def is_openai_configured() -> bool:
    return bool(settings.OPENAI_API_KEY)


def get_client() -> OpenAI:
    if not settings.OPENAI_API_KEY:
        raise AIServiceError("OPENAI_API_KEY não encontrada no ambiente.")
    return OpenAI(api_key=settings.OPENAI_API_KEY)


def _extract_response_text(response) -> str:
    text = getattr(response, "output_text", None)
    if text and text.strip():
        return text.strip()
    return "Não foi possível gerar resposta."


def classify_email_with_ai(email_text: str) -> str:
    try:
        client = get_client()

        prompt = f"""
Você é um classificador de emails corporativos do setor financeiro.

Classifique o email abaixo em apenas UMA categoria:

- Produtivo: exige ação prática, resposta operacional, análise, envio de informação,
  acompanhamento de solicitação, validação de documento, suporte, status ou solução de problema.
- Improdutivo: não exige ação prática, sendo agradecimento, felicitação, cumprimento,
  mensagem social, mensagem genérica ou conversa sem necessidade de retorno operacional.

Responda SOMENTE com uma palavra:
Produtivo
ou
Improdutivo

Email:
\"\"\"
{email_text}
\"\"\"
"""

        response = client.responses.create(
            model=settings.OPENAI_MODEL,
            input=prompt,
        )

        result = _extract_response_text(response).lower().strip()

        if result.startswith("improdutivo"):
            return "Improdutivo"

        return "Produtivo"

    except Exception as exc:
        raise AIServiceError(f"Erro ao classificar email com IA: {exc}") from exc


def suggest_reply_with_ai(email_text: str, category: str) -> str:
    try:
        client = get_client()

        prompt = f"""
Você é um assistente corporativo do setor financeiro.

Sua tarefa é gerar uma RESPOSTA DE EMAIL pronta para envio ao remetente do email recebido.

IMPORTANTE:
- Escreva como resposta de email.
- Não explique o email.
- Não faça análise.
- Não dê recomendações internas.
- Não diga "parece que", "recomendo que", "esse email indica".
- Entregue apenas o texto da resposta que seria enviada ao remetente.

Regras:
- Responda em português do Brasil.
- Tom profissional, cordial e objetivo.
- A resposta deve estar pronta para copiar e enviar.
- Máximo de 5 linhas.
- Não use markdown.
- Não invente informações específicas que não estejam no email.
- Se for Produtivo, confirme recebimento e informe próximo passo ou retorno.
- Se for Improdutivo, agradeça de forma breve e cordial.

Categoria identificada: {category}

Email recebido:
\"\"\"
{email_text}
\"\"\"

Gere somente a resposta do email.
"""

        response = client.responses.create(
            model=settings.OPENAI_MODEL,
            input=prompt,
        )

        return _extract_response_text(response)

    except Exception as exc:
        raise AIServiceError(f"Erro ao gerar resposta com IA: {exc}") from exc