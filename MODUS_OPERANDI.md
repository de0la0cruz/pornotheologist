# MODUS OPERANDI — Pornotheologist

Updated Thu Dec 3, 2026 (America/Detroit). Upstream hub: `GbotAR0 · Agentastic Relay`.

## 1. The loop
Every input (owner message, room message, read result, agent response) runs the same loop:

| # | Step | What happens | Gate |
|---|---|---|---|
| 1 | **Read** | Pull public posts, mentions, replies, trends and analytics actually visible | read-only |
| 2 | **Discern** | `discern.py` decides which knowledge files and ledger need a write-forward update | classify-only |
| 3 | **Draft** | Write the post, thread, script, caption or episode | local only |
| 4 | **Stage** | Prepare media + captions per platform; build intent links / drafts | local only |
| 5 | **Owner OK** | Present the exact item; wait for an explicit "yes, post this" | **hard gate** |
| 6 | **Record** | Append a block to `ledger/cosmos_chain.jsonl` and update docs write-forward | append-only |

Reading is not acting. Publishing, replying, messaging and uploading are acts and always wait for step 5.

## 2. Cross-platform scope
| Platform | Handle / surface | Priority |
|---|---|---|
| X | `@pornotheologist` | primary |
| Facebook | AntiGod page | active |
| Instagram | `@edgar.dela.cruz` and `@pure_atheologist` | active |
| Bluesky | `edgarinthemoment.bsky.social` | active |
| Threads | `@pure_atheologist` | active |
| YouTube | `@Daidalos_Zeus` (videos + YouTube Podcasts) | active |
| Spotify Podcasts | owner's native account | active |
| Apple Podcasts | owner's native Apple account | active |
| Truth Social | — | deprioritized |

Account sign-ins are the owner's own and happen only in the owner's 1:1 chat, never in a group room.
No account identifiers beyond public handles are stored here.

## 3. Long-form rule
Long text is drafted as a **standalone post first**; it overflows into a thread only past the platform's
character cap (`x-standalone-then-overflow-thread`).

## 4. Series discipline
- *The Vaginal Folds of Relativity* is an ongoing series; its own process continues untouched.
- Standalones (e.g. `GM-066`) live *within* the series without altering its cadence.

## 5. Daily growth & audience brief (routine)
Weekdays around 9:00 AM ET, read-only: activity up/down and by how much, views up/down and by how much,
visible audience profile, the content and themes that are working, and the themes to lean into next.
Delivered to the owner's 1:1 chat. Numbers only from real reads; snapshot-to-snapshot comparisons only.

## 6. Hosts and parity
Canonical: Mac Studio + Linux box. Mirrors: Mac Mini, MacBook Air. Edit canonical, mirror forward, verify
`SHA256SUMS` on each host. Unreachable hosts are reported as pending, never as synced.

## 7. Voice rule (standing, 2026-12-03)
All voices for every audio, video and podcast deliverable (female and/or male, French or English as specified)
are generated with the owner's **ElevenLabs AI "Creator" subscription through Chrome**. This sits inside step 4
(Stage) of the loop; sign-in happens only in the owner's 1:1 chat. See `SOP.md` SOP-09. No credentials stored.

## 8. Laws
Zero deletions · no force-push · no visibility changes · zero secrets/PII · never claim LIVE/GREEN without
read-back evidence · never invent metrics · never publish without explicit OK.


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
