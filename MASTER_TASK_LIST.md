# Master Task List — Pornotheologist

Updated Thu Dec 3, 2026 (America/Detroit). Machine-readable copy: [`TASKS.json`](TASKS.json).
Status keys: `done` · `in_progress` · `blocked` · `waiting_owner` · `queued` · `routine`.

## A. GM-066 `Pornotheology-is-dead` (`gm-066`)
| ID | Task | Status |
|---|---|---|
| GM-01 | French script (standalone within *The Vaginal Folds of Relativity*) | done |
| GM-02 | French narration MP3 (~7 min) | in_progress |
| GM-03 | Animated George Condo sketch video for the full narration length | in_progress |
| GM-04 | Captions: X, Facebook, IG ×2, Bluesky, Threads, YouTube; podcast metadata | in_progress |
| GM-05 | Owner review + explicit publish OK per platform (1:1 chat) | waiting_owner |
| GM-06 | Publish to podcast channels (YouTube Podcasts, Spotify, Apple) after OK | queued |

## B. Daily growth & audience brief (`growth`)
| ID | Task | Status |
|---|---|---|
| GR-01 | Weekday ~9:00 AM ET brief: activity/view deltas, audience profile, winning themes | routine |
| GR-02 | First baseline snapshot (private, outside git) | queued |
| GR-03 | Confirm weekends / hour with owner | waiting_owner |

## C. Cross-platform staging & sign-in handoffs (`cross-platform`)
| ID | Task | Status |
|---|---|---|
| XP-01 | Per-platform staging templates (X, FB, IG ×2, Bluesky, Threads, YouTube) | in_progress |
| XP-02 | Native sign-ins for each platform — owner, in 1:1 chat only | waiting_owner |
| XP-03 | Truth Social | deprioritized |

## D. App, Ollama & runner (`app`)
| ID | Task | Status |
|---|---|---|
| AP-01 | SOUL, MODUS_OPERANDI, SOP, MEMORY, CONTEXT_DUMP, MASTER_TASK_LIST | done |
| AP-02 | `discern.py` discerner agent (Ollama / Discerner / rule fallback) | done |
| AP-03 | `run.exe` (GbotAR0 shared launcher file) + `runner/run.py` reference implementation | done |
| AP-04 | Push to `de0la0cruz/pornotheologist` `main` | queued (host push) |

## E. Parity & double-ledger bridge (`ledger`)
| ID | Task | Status |
|---|---|---|
| LG-01 | `pornotheologist-ledger-1` genesis + today's blocks; `verify` = VALID | done |
| LG-02 | `RHIZOME_BRIDGE.json` → GbotAR0, Chaucer, AGNG2 (public pointers only) | done |
| LG-03 | Hub pointer files in `GbotAR0/apps/pornotheologist/` (GbotAR0 commits) | in_progress |
| LG-04 | Mirror to Studio, Mini, Air; `sha256sum -c SHA256SUMS` on each | queued |

## F. ElevenLabs Creator voice pipeline (`voice`)
| ID | Task | Status |
|---|---|---|
| VO-01 | Standing rule: all video/podcast voices (F/M, FR/EN) via ElevenLabs "Creator" through Chrome (SOP-09) | done |
| VO-02 | Owner's ElevenLabs/Chrome sign-in — owner, in 1:1 chat only | waiting_owner |
| VO-03 | Re-voice `GM-066` v2 dialogue (female + male French voices) in ElevenLabs, rebuild MP3 + video audio | queued |
| VO-04 | Integrate rule across all apps/hosts (SOP, MO, master list, memory, git tree) | in_progress |

## G. Rhizome control-room structure (`rhizome`)
This work follows the comprehensive `.md` list of the rhizome structure of all ~180
apps, which is GbotAR0's hub deliverable. Next commands after that list: adopt the
structure here (this section), then wait for the hub's `build-registry.py` to emit
the `pornotheologist` entry from the real Studio folders (do not hand-author
`registry.json` in this repo).

| ID | Task | Status |
|---|---|---|
| RZ-01 | Adopt the 2026-12-03 rhizome control-room modus operandi (MO §9, SOP-10, MEMORY) | done |
| RZ-02 | Hub `build-registry.py` emits slug `pornotheologist` in `group/02-independent-bot-apps` (public metadata only; not hand-authored here) | queued |
| RZ-03 | Host heartbeat every 5 min through `HostStatusAgent` + `state/LAST_EDGE.json` | queued |
| RZ-04 | `/app/pornotheologist` (status, ledger height, `run.exe` commands) and `/topology` (`/rhizome`) projection | queued |
| RZ-05 | Cloudflare Access (Zero Trust) on `/` and `/topology` after the owner attaches the domain (preferably `edgaraiapps.com`; pending on the owner) | waiting_owner |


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
