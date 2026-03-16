# Email AI Classifier

Aplicação web desenvolvida em **Python + FastAPI** para **classificação automática de emails** em duas categorias:

- **Produtivo**
- **Improdutivo**

Além da classificação, a aplicação também gera uma **resposta sugerida automaticamente**, utilizando integração com a **OpenAI API** e mantendo um **fallback local** baseado em heurísticas, para garantir funcionamento mesmo em caso de indisponibilidade do serviço de IA.

---

## Visão geral

Este projeto foi criado para automatizar a triagem inicial de emails corporativos, reduzindo esforço manual e acelerando o tratamento de mensagens recebidas.

A aplicação permite duas formas de entrada:

- colar manualmente o conteúdo do email
- enviar um arquivo `.txt` ou `.pdf`

Após isso, o sistema:

1. valida a entrada
2. extrai o conteúdo do email
3. realiza um pré-processamento textual
4. classifica o email
5. gera uma sugestão de resposta

---

## Principais funcionalidades

- Autenticação simples via sessão
- Interface web com HTML + CSS + Jinja2
- Upload de arquivos `.txt` e `.pdf`
- Inserção manual de texto
- Extração de texto de arquivos
- Pré-processamento NLP com NLTK
- Classificação automática do email
- Geração de resposta sugerida com OpenAI
- Fallback local de classificação e resposta
- Tratamento de erros para entradas inválidas

---

## Tecnologias utilizadas

### Backend

- Python 3.12
- FastAPI
- Uvicorn
- Jinja2
- Starlette Session Middleware
- Pydantic

### Processamento de texto

- NLTK
- pdfplumber

### IA

- OpenAI API

### Deploy

- Render

---

## Estrutura do projeto

```bash
email-ai-classifier/
├── app/
│   ├── core/
│   │   ├── config.py
│   │   └── exceptions.py
│   │
│   ├── routers/
│   │   ├── auth.py
│   │   ├── common.py
│   │   ├── pages.py
│   │   └── process.py
│   │
│   ├── schemas/
│   │   └── email.py
│   │
│   ├── services/
│   │   ├── ai/
│   │   │   ├── __init__.py
│   │   │   └── ai_client.py
│   │   └── email/
│   │       ├── __init__.py
│   │       ├── classifier.py
│   │       ├── input_validator.py
│   │       ├── nlp.py
│   │       └── parser.py
│   │
│   ├── static/
│   │   └── style.css
│   │
│   ├── templates/
│   │   ├── index.html
│   │   └── login.html
│   │
│   └── main.py
│
├── README.md
├── render.yaml
└── requirements.txt
```

---

## Arquitetura resumida

A aplicação foi organizada por responsabilidade:

- **`routers/`**: camada web e fluxo HTTP
- **`core/`**: configurações e exceções customizadas
- **`schemas/`**: modelos de entrada e saída
- **`services/ai/`**: comunicação com a OpenAI
- **`services/email/`**: pipeline de processamento de email

Essa separação melhora a manutenção, a leitura do projeto e evita concentrar toda a lógica em um único arquivo.

---

## Como executar o projeto localmente

### Pré-requisitos

Antes de começar, você precisa ter instalado:

- Git
- Python 3.12+
- pip

Também é recomendado ter:

- acesso à internet para o download inicial dos recursos do NLTK
- uma chave válida da OpenAI para testar o fluxo com IA

### 1. Clonar o repositório

```bash
git clone <URL_DO_REPOSITORIO>
cd email-ai-classifier
```

### 2. Criar e ativar o ambiente virtual

#### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Windows (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências do projeto

```bash
pip install -r requirements.txt
```

### 4. Criar o arquivo `.env`

Crie um arquivo chamado `.env` na raiz do projeto com este conteúdo:

```env
APP_NAME=Email AI Classifier
SECRET_KEY=sua_chave_secreta_aqui
APP_USERNAME=admin
APP_PASSWORD=admin123
OPENAI_API_KEY=sua_chave_openai
OPENAI_MODEL=gpt-4o-mini
MAX_EMAIL_CHARS=10000
```

### 5. Rodar a aplicação

```bash
uvicorn app.main:app --host 0.0.0.0 --port 10000
```

### 6. Acessar no navegador

Com a aplicação rodando, acesse:

```bash
http://localhost:10000
```

### 7. Login na aplicação

Use as credenciais configuradas no seu `.env`:

- `APP_USERNAME`
- `APP_PASSWORD`

---

## Variáveis de ambiente

| Variável | Descrição |
|---|---|
| `APP_NAME` | Nome da aplicação |
| `SECRET_KEY` | Chave usada para sessão |
| `APP_USERNAME` | Usuário do login web |
| `APP_PASSWORD` | Senha do login web |
| `OPENAI_API_KEY` | Chave da OpenAI |
| `OPENAI_MODEL` | Modelo utilizado na geração/classificação |
| `MAX_EMAIL_CHARS` | Limite máximo de caracteres do email |

---

## Comportamento da IA e fallback

A aplicação possui dois modos de funcionamento.

### Modo com IA

Quando a variável `OPENAI_API_KEY` está configurada corretamente, o sistema:

- classifica o email com a OpenAI
- gera resposta sugerida com a OpenAI

### Modo fallback

Se a IA falhar por qualquer motivo, como:

- chave inválida
- indisponibilidade do serviço
- erro de rede
- resposta inesperada

o sistema continua funcionando com regras locais:

- classificação heurística por palavras-chave
- resposta padrão baseada na categoria

Isso permite que a aplicação não dependa exclusivamente do serviço externo para operar.

---

## Arquivos aceitos

A aplicação aceita:

- `.txt`
- `.pdf`

Arquivos com outras extensões são rejeitados com mensagem de erro apropriada.

---

## Limitações conhecidas

- A autenticação é simples e pensada para uso controlado, não para ambiente corporativo produtivo
- O processamento NLP é propositalmente leve e não usa modelo treinado
- O fallback local é heurístico e menos preciso que o fluxo com IA
- A extração de PDF depende da qualidade do texto incorporado no arquivo
- PDFs baseados apenas em imagem não passam por OCR nesta versão
- Processamento para arquivos maiores
---

## Decisões técnicas do projeto

### FastAPI

Escolhido por ser leve, moderno, simples de estruturar e excelente para aplicações web pequenas e APIs.

### Jinja2

Utilizado para manter uma interface web server-side simples, rápida de implementar e fácil de testar.

### NLTK

Usado para enriquecer o pipeline de pré-processamento textual sem aumentar muito a complexidade do projeto.

### OpenAI com fallback local

A IA melhora a qualidade da classificação e da resposta, enquanto o fallback garante robustez operacional.

---

## Deploy no Render

O projeto inclui arquivo `render.yaml` para facilitar o deploy.

### Build command

```bash
pip install -r requirements.txt
```

### Start command

```bash
uvicorn app.main:app --host 0.0.0.0 --port 10000
```

No ambiente do Render, lembre-se de configurar as variáveis de ambiente necessárias.

---

## Melhorias futuras

- suporte a OCR para PDFs baseados em imagem
- histórico de classificações
- autenticação mais robusta
- testes automatizados
- logs estruturados
- fila de processamento para arquivos maiores
- painel com métricas de uso
- exportação de resultados

---
