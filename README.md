# SecResearchAI

**A source-grounded AI assistant for defensive cybersecurity research.**

SecResearchAI turns user-supplied research notes and source excerpts into a structured security research brief. It is designed to keep evidence and uncertainty visible rather than inventing technical claims.

## Features

- Local JSON input for a topic, context, and source excerpts.
- Offline template mode; no API key or network call required.
- Optional OpenAI provider through an environment variable.
- Source labels (`[S1]`, `[S2]`) included in the AI prompt for traceability.
- Markdown and JSON report output.
- Input size limits and URL format validation.
- Prompt instructions treat source excerpts as untrusted data.
- GitHub Actions workflow for Python 3.10–3.13.

## Scope and safety

This project is for defensive research, learning, security awareness, and remediation planning. It does not scan targets, connect to systems, retrieve URLs, run exploit code, generate payloads, or validate vulnerabilities. It only processes the local JSON file supplied by the user.

The AI provider may produce incorrect or incomplete content. Always verify findings against primary vendor advisories and official documentation. A source URL in the input is metadata only; the tool does not visit or verify it.

## Requirements

- Python 3.10+
- Optional: OpenAI API key only if using the `openai` provider.

## Install (Windows PowerShell)

    py -3 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    pip install -e ".[dev]"

For the optional AI provider:

    pip install -e ".[ai]"

## Prepare input

Edit `examples/research-input.json`. Replace placeholder excerpts with short excerpts from official sources that you are allowed to use.

## Usage

Offline template mode:

    secresearch examples/research-input.json

Choose output paths:

    secresearch examples/research-input.json --output reports/brief.md --json-output reports/brief.json

Optional AI mode (PowerShell):

    $env:OPENAI_API_KEY = "your-api-key"
    secresearch examples/research-input.json --provider openai --output reports/brief.md

The key is read from the environment and should never be committed to GitHub. API usage may incur charges depending on the provider and account.

## Tests

    pytest -q

## Project structure

    secresearchai/
    ├── agent.py
    ├── cli.py
    ├── io.py
    ├── models.py
    ├── prompts.py
    └── validation.py
    examples/
    tests/
    .github/workflows/tests.yml
    pyproject.toml
    README.md
    LICENSE

## Current limitations

- The project does not retrieve sources from the internet.
- It does not independently verify publication dates, source authenticity, or claims.
- Source citations depend on the supplied excerpts and model compliance.
- The current provider integration returns a single generated narrative in the executive-summary field; structured section extraction is a future enhancement.
- The tool is not a substitute for expert review.

## Disclaimer

Use only sources you are authorized to use. Review all generated content before relying on it or sharing it.
