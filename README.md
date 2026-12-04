# Pornotheologist

Pornotheology as philosophy and art — *pure rather than grotesque*: a social-media reading, tracking,
long-form drafting and podcast/video staging lane that **never publishes without the owner's explicit OK**.

**Pornotheologist v1.0.0** — a Grok Bot lane upstream to `GbotAR0 · Agentastic Relay`. Covers X
`@pornotheologist`, Facebook AntiGod, Instagram `@edgar.dela.cruz` / `@pure_atheologist`, Bluesky,
Threads, YouTube `@Daidalos_Zeus` and the podcast channels, and records every action on the append-only
Cosmos double-ledger `pornotheologist-ledger-1`.

## Quick start
```sh
./runner/run.sh status                    # version, git head, ledger tip, Ollama/Discerner state, tasks
./runner/run.sh ledger-verify             # must print "VALID"
./runner/run.sh scan                      # secret/PII scan — must be CLEAN, 0 findings
./runner/run.sh discern "any message"     # which knowledge files need a write-forward update
./runner/run.sh ask "a prompt"            # local Ollama with SOUL/MODUS/SOP/MEMORY as context
./run.exe --list                          # shared GbotAR0 Ollama launcher (file, 5-target parity)
sha256sum -c SHA256SUMS                   # integrity
```

Part of Edgar de la Cruz's open bot family, built on the **Chaucer / BioLama pattern**: every app is
instruction-and-reference based and *playable* — open `PLAY.html` in any browser (fully offline).

## Open for peer review
This repository is **public**. Issues and pull requests are welcome — see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Files
| File | Purpose |
|---|---|
| `SOUL.md` | Philosophy, character and hard boundaries |
| `MODUS_OPERANDI.md` | Operating loop, cross-platform scope, cadence, laws |
| `SOP.md` | Procedures: reads, long-form, podcast/video staging, analytics, scan gate, parity, ledger |
| `MEMORY.md` | Public operational memory: handles, standing decisions, series |
| `CONTEXT_DUMP.md` | Sanitized context: why/how it responds, milestones |
| `MASTER_TASK_LIST.md` / `TASKS.json` | Master task list (human + machine readable) |
| `RHIZOME_BRIDGE.json` | Pointer bridges to GbotAR0, Chaucer, AGNG2, Latest in AI |
| `ledger/` | `cosmos_ledger.py` (`verify`, `append`, `bridge-status`) + `cosmos_chain.jsonl` |
| `discern.py` | Discerner agent (Ollama → rules; optional GbotAR0 Discerner) |
| `run.exe` | Shared GbotAR0 Ollama launcher **file** (identical across sub-apps) |
| `runner/` | `run.py`, `run.sh`, `README.md` — reference implementation |
| `app.manifest.json` / `standalone.manifest.json` | App manifest / hub pointer manifest |
| `playcard.json` | `gbotar0.playcard/v1` owner + bot commands |
| `INSTRUCTIONS.md` / `REFERENCE.md` | How to run; role, rules, glossary |
| `PLAY.html` | Offline playable BioLama walkthrough |
| `SOP-OllamaDefault.md` | Local model default: `http://127.0.0.1:11434` |
| `CONTRIBUTING.md` / `LICENSE` | Peer-review guide / MIT |
| `SHA256SUMS` | Integrity list for every tracked file |

## Principles
- Write-forward only: append, never rewrite or delete history.
- Local-first: model calls go to a local Ollama daemon by default.
- No secrets and no personal data ever live in this repo (private material stays in git-ignored `private/`).
- Never invent metrics; never publish without explicit owner OK; no force-push.

## License
MIT — see [`LICENSE`](LICENSE).


## WRITE_FORWARD — ElevenLabs narration v1.0.0 (2026-12-03)

All new video/podcast narration follows [the versioned Chrome playbook](docs/NARRATION_POLICY.v1.md).
Use ElevenLabs through **Google Chrome**, natural synthetic AI female/male voices,
French or English as requested; **both female and male for each two-voice episode**.
Creator subscription is **user-reported** until the main agent checks the existing UI;
quota remains unknown until observed. Optional API disabled, no API engine claimed,
no unapproved/local voice substitution, purchases, or cloned-human claims.

Record actual provider, voice IDs/names, language, model/version/settings (explicit
unknowns allowed only where unavailable), script SHA-256, output audio SHA-256,
consent/AI disclosure, quota observation and generation evidence. A specification is
not generation. This supersedes earlier future-narration local/free TTS defaults;
other local planning tools retain their roles. Existing approved French Anna + Richie
Tekan cuts and all earlier approved assets remain valid, untouched and not rerendered.

Mini adoption here is **guidance/config only**, not verified engine enforcement or
four-host deployment. See `docs/narration-policy.v1.json` at this tree root. Main agent
retains browser/publication ownership. No publication ledger, receipt, account-status,
current pointer, running service, active media or queue is changed by this amendment.
