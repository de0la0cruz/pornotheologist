# runner/ — running pornotheologist with Ollama

Two entrypoints, both local-first (Ollama at `http://127.0.0.1:11434`, Discerner at `http://127.0.0.1:8795/discern`):

| Entrypoint | What it is |
|---|---|
| `../run.exe` | The **shared GbotAR0 launcher file** (identical across all GbotAR0 / Chaucer sub-apps; 5-target parity). `./run.exe --list`, `./run.exe status`, `./run.exe discern "<text>"` — classify/plan-only through Ollama, appends to the git-ignored `execution-log.md`. |
| `run.py` / `run.sh` | This app's reference implementation: deterministic status, discerner, ledger, scanner. |

## Setup
```sh
ollama serve &                       # local daemon on 127.0.0.1:11434
ollama pull qwen2.5:7b-instruct      # or any installed model (OLLAMA_MODEL overrides)
```

## Commands
```sh
./runner/run.sh status               # version, git head, ledger tip, Ollama/Discerner state, task counts
./runner/run.sh discern "text"       # which files need a write-forward update (Discerner -> Ollama -> rules)
./runner/run.sh ask "prompt"         # ask Ollama with SOUL/MODUS/SOP/MEMORY as context
./runner/run.sh ledger-verify        # pornotheologist-ledger-1 -> VALID
./runner/run.sh bridge-status        # bridge refs + GbotAR0 hub mirror tip
./runner/run.sh scan                 # secret/PII scan -> must be CLEAN, 0 findings
./runner/run.sh check                # SHA256SUMS
```
Everything works offline: if Ollama or the Discerner is down, `discern` falls back to deterministic rules
and `ask` reports `OLLAMA_OFFLINE` instead of guessing.
