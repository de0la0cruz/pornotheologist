#!/usr/bin/env python3
"""Pornotheologist Cosmos double-ledger (append-only, SHA-256 hash-chained).

chain_id: pornotheologist-ledger-1   Zero dependencies. Python 3.9+.

Double-ledger: every block is (1) written to this repo's chain and (2) carries
`bridge_refs` + a `mirror` entry naming the GbotAR0 hub pointer where the tip is
mirrored. Bridge refs are public URL / chain_id pointers only (no private
content, no merged git history). This is a local hash chain with a Cosmos-shaped
layout; it is NOT a running validator and is NOT broadcast to any public chain.

Usage:
  cosmos_ledger.py verify                       # exit 0 = VALID
  cosmos_ledger.py append --summary "..." [--files a b] [--source-host box]
        [--source-origin owner_message] [--base-approval-host box|Studio] [--event-time ISO]
  cosmos_ledger.py bridge-status                # bridge refs + hub mirror pointer check
  cosmos_ledger.py tip | show [--last N]
"""
import argparse
import datetime as _dt
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CHAIN_PATH = os.environ.get("PORNO_CHAIN_PATH", os.path.join(HERE, "cosmos_chain.jsonl"))
CHAIN_ID = "pornotheologist-ledger-1"
SCHEMA = "pornotheologist.ledger.block.v1"
GENESIS_PREV = "0" * 64
HUB_POINTER = "GbotAR0/apps/pornotheologist/"
HUB_LOCAL = os.environ.get("GBOTAR0_APP_DIR", "/workspace/GbotAR0/apps/pornotheologist")
BRIDGE_REFS = [
    {"id": "gbotar0", "repo": "https://github.com/de0la0cruz/GbotAR0", "pointer": HUB_POINTER},
    {"id": "chaucer", "repo": "https://github.com/de0la0cruz/chaucer-archive"},
    {"id": "agng2", "repo": "https://github.com/de0la0cruz/agng2-maintainer", "chain_id": "agng2-ledger-1"},
]
APPROVAL_HOSTS = ("Studio", "box")


def _et():
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo("America/Detroit")
    except Exception:
        return _dt.timezone(_dt.timedelta(hours=-5), "ET")


def now_et():
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).astimezone(_et()).isoformat()


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def block_hash(block):
    return hashlib.sha256(canonical({k: v for k, v in block.items() if k != "hash"}).encode("utf-8")).hexdigest()


def load(path=CHAIN_PATH):
    out = []
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            if line.strip():
                try:
                    out.append(json.loads(line))
                except ValueError:
                    raise SystemExit("ledger line %d is not valid JSON" % n)
    return out


def verify(blocks):
    problems, prev = [], GENESIS_PREV
    for i, b in enumerate(blocks):
        if b.get("index") != i:
            problems.append("index %r at position %d" % (b.get("index"), i))
        if b.get("chain_id") != CHAIN_ID:
            problems.append("chain_id mismatch at %d" % i)
        if b.get("prev_hash") != prev:
            problems.append("prev_hash break at %d" % i)
        if block_hash(b) != b.get("hash"):
            problems.append("hash mismatch at %d" % i)
        if not str(b.get("summary", "")).strip():
            problems.append("empty summary at %d" % i)
        if b.get("base_approval_host") not in APPROVAL_HOSTS:
            problems.append("base_approval_host invalid at %d" % i)
        if not b.get("bridge_refs"):
            problems.append("missing bridge_refs at %d" % i)
        prev = b.get("hash")
    return (not problems), problems


def one_sentence(text):
    s = " ".join(str(text).split())
    if not s:
        raise SystemExit("summary must not be empty")
    return s if s[-1] in ".!?" else s + "."


def make_block(index, prev_hash, summary, files=None, source_host="box", source_origin="action",
               base_approval_host="box", event_time=None):
    b = {
        "schema": SCHEMA,
        "chain_id": CHAIN_ID,
        "index": index,
        "timestamp": now_et(),
        "event_time": event_time,
        "source_host": source_host,
        "source_origin": source_origin,
        "base_approval_host": base_approval_host,
        "summary": one_sentence(summary),
        "files_touched": sorted(set(files or [])),
        "double_entry": {"ledger": CHAIN_ID, "mirror": HUB_POINTER},
        "bridge_refs": BRIDGE_REFS,
        "prev_hash": prev_hash,
    }
    b["hash"] = block_hash(b)
    return b


def _write(block, path=CHAIN_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(canonical(block) + "\n")
        fh.flush()
        os.fsync(fh.fileno())


def append(summary, files=None, source_host="box", source_origin="action", base_approval_host="box",
           event_time=None, path=CHAIN_PATH):
    if base_approval_host not in APPROVAL_HOSTS:
        raise SystemExit("base_approval_host must be one of %s" % (APPROVAL_HOSTS,))
    blocks = load(path)
    ok, problems = verify(blocks)
    if not ok:
        raise SystemExit("refusing to append to a broken chain: %s" % "; ".join(problems[:5]))
    if blocks:
        idx, prev = blocks[-1]["index"] + 1, blocks[-1]["hash"]
    else:
        idx, prev = 0, GENESIS_PREV
    b = make_block(idx, prev, summary, files, source_host, source_origin, base_approval_host, event_time)
    _write(b, path)
    return b


def bridge_status():
    blocks = load()
    ok, problems = verify(blocks)
    tip = blocks[-1] if blocks else {}
    hub = {"path": HUB_LOCAL, "present": os.path.isdir(HUB_LOCAL)}
    if hub["present"]:
        for f in ("standalone.manifest.json", "RHIZOME_BRIDGE.json", "run.exe"):
            hub[f] = os.path.exists(os.path.join(HUB_LOCAL, f))
        try:
            with open(os.path.join(HUB_LOCAL, "standalone.manifest.json"), encoding="utf-8") as fh:
                hub["mirrored_tip"] = json.load(fh).get("ledger", {}).get("tip_hash")
        except Exception:
            hub["mirrored_tip"] = None
        hub["tip_in_sync"] = hub.get("mirrored_tip") == tip.get("hash")
    return {"chain_id": CHAIN_ID, "status": "VALID" if ok and blocks else "INVALID", "height": tip.get("index"),
            "tip_hash": tip.get("hash"), "bridge_refs": BRIDGE_REFS, "hub_mirror": hub, "problems": problems}


def main(argv=None):
    p = argparse.ArgumentParser(description="pornotheologist-ledger-1 CLI")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("verify")
    sub.add_parser("tip")
    sub.add_parser("bridge-status")
    s = sub.add_parser("show"); s.add_argument("--last", type=int, default=0)
    a = sub.add_parser("append")
    a.add_argument("--summary", required=True)
    a.add_argument("--files", nargs="*", default=[])
    a.add_argument("--source-host", default=os.environ.get("PORNO_HOST", "box"))
    a.add_argument("--source-origin", default="action")
    a.add_argument("--base-approval-host", default="box")
    a.add_argument("--event-time", default=None)
    args = p.parse_args(argv)
    if args.cmd == "verify":
        blocks = load(); ok, problems = verify(blocks)
        tip = blocks[-1] if blocks else {}
        print(json.dumps({"chain_id": CHAIN_ID, "status": "VALID" if ok and blocks else "INVALID",
                          "height": tip.get("index"), "blocks": len(blocks), "tip_hash": tip.get("hash"),
                          "problems": problems}, indent=2))
        return 0 if ok and blocks else 1
    if args.cmd == "append":
        b = append(args.summary, args.files, args.source_host, args.source_origin, args.base_approval_host, args.event_time)
        print(json.dumps({"appended": b["index"], "hash": b["hash"]}))
        return 0
    if args.cmd == "bridge-status":
        r = bridge_status(); print(json.dumps(r, indent=2)); return 0 if r["status"] == "VALID" else 1
    if args.cmd == "tip":
        blocks = load(); print(json.dumps({"height": blocks[-1]["index"], "hash": blocks[-1]["hash"]} if blocks else {})); return 0
    if args.cmd == "show":
        blocks = load()
        for b in blocks[-args.last:] if args.last else blocks:
            print("%3d %s %s" % (b["index"], b["hash"][:12], b["summary"]))
        return 0
    p.print_help(); return 2


if __name__ == "__main__":
    sys.exit(main())
