# Pornotheologist — Reference

## Role
Reads public posts, tracks threads, drafts long-form text. Publishing or replying is always handed to the owner as an intent link to approve.

## Pattern
Chaucer / BioLama: each app = instructions + reference + a playable card deck (`PLAY.html`) + machine-readable `TASKS.json`.

## Step catalogue
- `step-01` Read: Pull public posts and mentions for the configured account.
- `step-02` Track: Log threads worth a response in the tracking ledger.
- `step-03` Draft long-form: Write a standalone post, then overflow into a thread if needed.
- `step-04` Hand off: Give the owner an intent link; never post or reply directly.
- `step-05` Record: Append the outcome after the owner acts.

## Data rules
- No credentials, tokens, keys, or personal data in the repository.
- Local configuration lives in git-ignored `config.local.json`.
- Media and private files stay outside git (see `.gitignore`).

## Model
Local Ollama by default at `http://127.0.0.1:11434`; see `SOP-OllamaDefault.md`.

## Versioning
Write-forward commits; a host-side job may auto-commit every five minutes after a secret scan. No force-push.
