# Email AI Classifier

Aplicação web em Python para classificação automática de emails em:

- Produtivo
- Improdutivo

Além disso, a aplicação sugere uma resposta automática com apoio de IA.

## Tecnologias utilizadas

- FastAPI
- HTML + CSS
- Jinja2
- NLTK
- pdfplumber
- OpenAI API

## Funcionalidades

- Upload de arquivos `.txt` e `.pdf`
- Inserção manual de texto
- Extração de conteúdo
- Pré-processamento NLP
- Classificação automática do email
- Geração de resposta sugerida
- Interface web simples e intuitiva

## Estrutura do projeto

```bash
email-ai-classifier/
│
├── app/
│   ├── main.py
│   ├── services/
│   ├── static/
│   └── templates/
│
├── samples/
├── .env.example
├── requirements.txt
├── README.md
└── render.yaml