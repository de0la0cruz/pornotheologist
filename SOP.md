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
