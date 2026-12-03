# Pornotheologist — Instructions

## Prerequisites
- Git, a browser, and (optional) a local Ollama daemon at `http://127.0.0.1:11434` (see `SOP-OllamaDefault.md`).

## Play it
Open `PLAY.html` in a browser. It works offline and walks you through each step below. Progress is kept in your browser only.

## Run it
1. **Read** — Pull public posts and mentions for the configured account.
2. **Track** — Log threads worth a response in the tracking ledger.
3. **Draft long-form** — Write a standalone post, then overflow into a thread if needed.
4. **Hand off** — Give the owner an intent link; never post or reply directly.
5. **Record** — Append the outcome after the owner acts.

## Guardrails
- Write-forward: every run appends; nothing is overwritten or deleted.
- Any external act (posting, sending, publishing) needs explicit owner approval.
- Run a secret scan before every commit.
