# ANP Scrapling POC

POC em Python para testar a coleta de normativos da ANP (portal Atos Oficiais) usando o Scrapling.

## Objetivo

- Abrir a listagem de atos da ANP superando a proteção rigorosa de anti-bot (Cloudflare).
- Extrair os dados dos atos (título limpo, link completo e ementa) diretamente da página de resultados.
- Salvar a saída em `output/anp_regulations.json` para validação e comparação.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
# optional: only if your APT sources are healthy
scrapling install

## Refs
https://github.com/devwelljr/ANP-SCRAPLING-POC

https://atosoficiais.com.br/anp
