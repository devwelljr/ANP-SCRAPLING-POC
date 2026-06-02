from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable

# Importando o DynamicFetcher para usar o navegador real (headed)
from scrapling.fetchers import DynamicFetcher

OUTPUT_PATH = Path("output/anp_regulations.json")
START_URL = "https://atosoficiais.com.br/anp?q=&date_start=01-01-2026&date_end=30-06-2026"

@dataclass
class RegulationItem:
    title: str
    href: str | None
    teaser: str | None = None

def extract_regulations(page) -> list[RegulationItem]:
    items: list[RegulationItem] = []

    # Iteramos sobre cada link de ato dentro da listagem
    for card in page.css(".listagem-leis a.btn-lei-lista"):
        
        # O link já está direto no atributo do card atual
        href = card.css("::attr(href)").get()
        
        # TRUQUE DO TÍTULO: O título vem quebrado e com um <label> indesejado dentro. 
        # Usamos xpath para pegar apenas os textos pertencentes DIRETAMENTE ao span.
        title_parts = card.xpath('./span[@rel="title"]/text()').getall()
        
        # Limpamos os espaços em branco e juntamos tudo em uma string limpa
        title = " ".join([t.strip() for t in title_parts if t.strip()])
        
        # A ementa/teaser fica isolada no span com rel="text"
        teaser = card.css('span[rel="text"]').text

        if title:
            # Completa a URL caso ela venha relativa
            if href and href.startswith("/"):
                href = f"https://atosoficiais.com.br{href}"
                
            items.append(
                RegulationItem(
                    title=title,
                    href=href,
                    teaser=teaser.strip() if teaser else None,
                )
            )

    return items

def save_json(items: Iterable[RegulationItem], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps([asdict(item) for item in items], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

def main() -> int:
    print("Abrindo o navegador na sua tela (Modo VISÍVEL)...")
    print("⚠️ ATENÇÃO: Se aparecer o desafio do Cloudflare ('Verificando se você é humano'), clique na caixa manualmente!")
    
    # headless=False abre o Chromium visível. network_idle=True espera a página carregar por completo.
    page = DynamicFetcher.fetch(START_URL, headless=False, network_idle=True)
    
    print(f"\nStatus do request: {page.status}")
    print(f"Bypass concluído! Foram carregados {len(page.text)} caracteres de HTML.")
    
    items = extract_regulations(page)
    save_json(items, OUTPUT_PATH)
    
    print(f"Coletados {len(items)} itens em {OUTPUT_PATH}")
    return 0

if __name__ == "__main__":
    main()