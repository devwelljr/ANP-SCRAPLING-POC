# Agent Guide

This repository is a Python POC for collecting ANP regulations (from Atos Oficiais) using Scrapling.

## Goal

- Fetch the ANP results page with a predefined date filter.
- Extract regulation cards (title, link, and teaser/ementa) from the list page.
- Save the result to `output/anp_regulations.json`.

## Important Context

- The Atos Oficiais portal uses an extremely strict Cloudflare protection that currently blocks standard HTTP requests, and even headless/headed `DynamicFetcher` or `StealthyFetcher` automated sessions.
- **Current Bypass Strategy:** We are using `FetcherSession` to perform a session hijack. This requires manually passing a valid `cf_clearance` cookie and the exact `User-Agent` from a real browser session to bypass the 403 Forbidden blocks.
- Keep the POC separate from the main application/monolith.

## Project Layout

- `src/anp_scrapling_poc/main.py`: main extraction logic.
- `scripts/fetch_anp_regulations.py`: runnable entry point.
- `output/`: generated JSON output.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
# optional: only if your APT sources are healthy
scrapling install
pip install -e .