# SOP — Pornotheologist

Standard Operating Procedures. Each SOP ends with a ledger block (`ledger/cosmos_ledger.py append`).

## SOP-01 Public X reads
1. Read `@pornotheologist` profile, recent posts, mentions and replies with the connected read tools.
2. Pull current trends relevant to active topics.
3. Record only what was actually returned; mark unavailable fields `unavailable`. No invented metrics.

## SOP-02 Long-form: standalone, then overflow thread
1. Draft the full text as one standalone post.
2. If it exceeds the cap, keep the strongest complete thought in post 1 and overflow the rest into a numbered thread.
3. Produce an `https://x.com/intent/post` link or a staged draft. **Never post directly.**

## SOP-03 Podcast / video staging
1. Script (language as requested, e.g. French) → narration MP3 → video (e.g. animated sketch still) at script length.
2. Captions per platform (X, Facebook, Instagram ×2, Bluesky, Threads, YouTube) + podcast metadata (YouTube Podcasts, Spotify, Apple).
3. Media files stay outside git (see `.gitignore`); the repo tracks only public-safe metadata.
4. Hand the finished files to the owner in the 1:1 chat for review and explicit publish OK, per platform.

## SOP-04 Daily analytics snapshot comparison
1. Read today's visible numbers (posts, impressions/views, engagements, followers) per platform.
2. Compare with the previous saved snapshot: absolute and percentage deltas.
3. Summarize visible audience profile and top-performing themes; recommend themes to lean into.
4. Snapshots with account data stay private (outside git). Public repo holds only the method.

## SOP-05 Secret / PII scan gate
Run `python3 runner/run.py scan` before every commit. Must return `CLEAN` with 0 findings
(no emails, phone numbers, tokens, keys, private keys). A finding blocks the commit.

## SOP-06 4-host parity
Canonical edit on Studio/box → commit locally → mirror to Mini and Air → `sha256sum -c SHA256SUMS` on each.
Report each host as `PARITY` or `pending`. Never `codex update`; no force-push.

## SOP-07 Double-ledger logging
Each real action = one block in `ledger/cosmos_chain.jsonl` (`pornotheologist-ledger-1`) with a dated
one-sentence summary, files touched, source host/origin, base approval host and `bridge_refs` to GbotAR0,
Chaucer and AGNG2 (public pointers only). The hub pointer `GbotAR0/apps/pornotheologist/` mirrors the
tip (second ledger side). Verify with `python3 ledger/cosmos_ledger.py verify` → `VALID` before and after.

## SOP-08 Discernment
After every message/activity/response run `python3 discern.py "<text>"`; apply the listed write-forward
updates (max 8 files per input; ask the owner if more).

## SOP-09 Voice generation (ElevenLabs Creator via Chrome) — standing rule, 2026-12-03
Applies to every video, podcast and audio deliverable from now on.
1. **Engine:** all voices (female and/or male, French or English as specified per item) are generated with the
   owner's **ElevenLabs AI "Creator" tier** subscription, operated **through Chrome**. Other TTS engines are
   no longer the default; use one only if the owner explicitly asks.
2. **Per item:** record the script, language, voice roles (e.g. female/male) and chosen ElevenLabs voice names in
   the staging notes (public-safe metadata only); generate each line/segment in ElevenLabs, export, and assemble
   the MP3 and the video soundtrack at the required length.
3. **Sign-in:** the owner's ElevenLabs/Chrome sign-in happens only in the owner's own 1:1 chat, never in a group
   room. No credentials, account emails, API keys or cookies are stored in this repo.
4. **Credits:** the Creator plan has a monthly character quota; check remaining credits before long dialogues and
   tell the owner if a script would exceed them. Do not invent quota numbers.
5. **Disclosure:** keep the synthetic-voice disclosure on platforms that ask for it (e.g. YouTube).
6. **Gate unchanged:** the owner reviews the MP3/video first; publishing still needs explicit OK per platform.
7. Media files stay outside git (`.gitignore`); log the action as a block (SOP-07).

## SOP-10 Rhizome control-room participation (2026-12-03)
How this standalone app takes part in the owner's Cloudflare Workers Free control room
(SQLite Durable Objects + Agents SDK) inside `Edgar's AI Applications/` on every host.
Project folder: `edgardaiappswebsite/` (or `edgar-ai-apps/`); a single tree, no parallel
copy. Domain locked to the name the owner actually purchases (preferably `edgaraiapps.com`);
domain and Cloudflare Access are pending on the owner.

1. **Registry (hub-generated, not hand-authored here):** the hub's `build-registry.py`
   walks the real folders on Studio and emits `src/registry.json`, the single source of
   truth on every deploy and every `/api/registry` call. This repo does not add or edit
   `registry.json` or `build-registry.py`. On the hub's next build, this app is expected
   to appear as slug `pornotheologist` in group `group/02-independent-bot-apps`, with
   public metadata only (no paths, content, or secrets). AGNG2 entries in that registry
   remain name plus a pointer-only flag.
2. **`/app/pornotheologist`:** the control-room page generated from the registry shows
   this app's status, `pornotheologist-ledger-1` height, and `run.exe` commands.
3. **`/topology` (also `/rhizome`):** a live graph of hosts → groups → apps, projected
   from the same WebSocket stream that feeds the control room; no new storage. Public
   read-only routes: `/api/registry` and `/health`.
4. **Heartbeats:** this app's presence is reported through the host's `HostStatusAgent`
   instance (`studio` / `mini` / `air` / `box`) every 5 minutes (launchd on the Macs,
   systemd on the box). Each host keeps `state/LAST_EDGE.json` with the last successful
   heartbeat so it can resume after sleep without double-claiming jobs.
5. **Writes and Access:** control-room writes require the `x-edgar-key` header (no key
   material is stored in this repo). Cloudflare Access (Zero Trust) in front of `/` and
   `/topology` is a next step after the domain is attached; it is pending on the owner
   and does not block earlier steps. v1 UI is inline HTML plus a WebSocket in
   `src/index.ts` (may move to Cloudflare Pages later without rewriting Durable Objects).
6. **Deploy order** (hub): tooling → domain → deploy → secret → heartbeats → verify.
7. **Unchanged gates:** nothing in this app posts publicly; publishing still needs the
   owner's explicit OK per item (SOP-02 / SOP-03). Never claim GREEN or LIVE. Log the
   documentation action as a block (SOP-07).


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


## WRITE_FORWARD — Creator account evidence, 2026-12-04 ~00:55 UTC

Creator plan is now **VERIFIED_UI**, based on Edgar's direct observation reported
in this chat of the existing ElevenLabs Chrome `/app/home` profile menu:
**My Workspace; total 131,000 credits; remaining 121,721 credits**. This supersedes
the earlier user-reported plan status above. [Dated evidence](docs/narration-account-observation.20261204T0055Z.json) records
the attribution; this sidecar did not inspect or control the browser. No email,
OAuth URL/token or credential is retained. The credit count is a snapshot only:
**refresh the balance before every future generation**, never reuse it as a live
entitlement. No generation, credit use, upgrade, API call or voice cloning occurred
in the reported sign-in. Existing approved cuts, Chrome ownership and all production
guards remain unchanged. Blank per-production specifications still require a fresh
observation and actual generated audio; this evidence does not complete them.
