#!/usr/bin/env python3
"""Pornotheologist runner — reference implementation behind the shared GbotAR0 `run.exe` launcher.

Commands:
  status            version, git head, ledger state, Ollama / Discerner reachability, task counts
  discern <text>    which knowledge files need a write-forward update (discern.py)
  ask <prompt>      ask the local Ollama model with this app's SOUL / MODUS / SOP / MEMORY as context
  ledger-verify     verify pornotheologist-ledger-1 (VALID / INVALID)
  scan [DIR ...]    secret / PII scan of public files (default: this repo + GbotAR0 hub pointer)
  check             verify SHA256SUMS
  sums              regenerate SHA256SUMS
  help              this help
Env: OLLAMA_HOST (default http://127.0.0.1:11434), OLLAMA_MODEL, DISCERNER_URL (default http://127.0.0.1:8795/discern)
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "ledger"))
import cosmos_ledger  # noqa: E402
import discern as discerner  # noqa: E402

OLLAMA = (os.environ.get("OLLAMA_HOST") or "http://127.0.0.1:11434").rstrip("/")
DISCERNER = os.environ.get("DISCERNER_URL", "http://127.0.0.1:8795/discern")
HUB_APP = os.environ.get("GBOTAR0_APP_DIR", "/workspace/GbotAR0/apps/pornotheologist")
SKIP_DIRS = {".git", "private", "__pycache__", "snapshots"}
SUMS = "SHA256SUMS"
CONTEXT_DOCS = ["SOUL.md", "MODUS_OPERANDI.md", "SOP.md", "MEMORY.md", "MASTER_TASK_LIST.md"]


def tracked_files(base=ROOT):
    out = []
    for root, dirs, files in os.walk(base):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for f in sorted(files):
            rel = os.path.relpath(os.path.join(root, f), base)
            if rel == SUMS or f.endswith(".pyc") or f in (".DS_Store", "execution-log.md"):
                continue
            out.append(rel)
    return sorted(out)


def sha(path):
    h = hashlib.sha256()
    with open(os.path.join(ROOT, path), "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def reach(url):
    try:
        urllib.request.urlopen(url, timeout=3)
        return "up"
    except urllib.error.HTTPError:
        return "up"  # responded (e.g. 405 on GET for a POST endpoint)
    except Exception:
        return "offline"


def git_head():
    try:
        return subprocess.check_output(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"],
                                       stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return None


def cmd_status():
    blocks = cosmos_ledger.load()
    ok, _ = cosmos_ledger.verify(blocks)
    with open(os.path.join(ROOT, "TASKS.json"), encoding="utf-8") as fh:
        tasks = json.load(fh)
    counts = {}
    for t in tasks.get("master_tasks", []):
        counts[t["status"]] = counts.get(t["status"], 0) + 1
    print(json.dumps({
        "app": "pornotheologist", "version": tasks.get("version"), "git_head": git_head(),
        "ledger": {"chain_id": cosmos_ledger.CHAIN_ID, "status": "VALID" if ok and blocks else "INVALID",
                   "height": blocks[-1]["index"] if blocks else None,
                   "tip_hash": blocks[-1]["hash"] if blocks else None},
        "ollama": {"endpoint": OLLAMA, "state": reach(OLLAMA + "/api/tags")},
        "discerner": {"endpoint": DISCERNER, "state": reach(DISCERNER)},
        "tasks": counts,
        "launcher": {"run.exe": os.path.isfile(os.path.join(ROOT, "run.exe"))},
    }, indent=2))
    return 0


def cmd_ask(prompt):
    ctx = ""
    for d in CONTEXT_DOCS:
        try:
            ctx += "\n\n=== %s ===\n%s" % (d, open(os.path.join(ROOT, d), encoding="utf-8").read()[:4000])
        except OSError:
            pass
    full = ("You are pornotheologist. Follow SOUL and MODUS_OPERANDI strictly: never invent metrics, never claim "
            "anything was published, never produce explicit content.%s\n\nOWNER PROMPT:\n%s" % (ctx, prompt))
    try:
        model = discerner._model()
        req = urllib.request.Request(OLLAMA + "/api/generate",
                                     json.dumps({"model": model, "prompt": full, "stream": False}).encode(),
                                     {"Content-Type": "application/json"})
        out = json.load(urllib.request.urlopen(req, timeout=int(os.environ.get("OLLAMA_TIMEOUT", "600"))))
        print((out.get("response") or "").strip())
        return 0
    except Exception as e:
        print(json.dumps({"status": "OLLAMA_OFFLINE", "endpoint": OLLAMA, "error": str(e)[:160],
                          "hint": "start `ollama serve` and pull a model, then retry"}, indent=2))
        return 3


# Patterns are assembled from parts so this file never matches itself.
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+" + "@" + r"[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<![\w/.:-])\+?1?[\s.-]?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}(?![\w/])")
SECRET = re.compile("|".join([
    "gh" + r"[pousr]_[A-Za-z0-9]{20,}", "github" + r"_pat_[A-Za-z0-9_]{20,}", "s" + r"k-[A-Za-z0-9_-]{20,}",
    "x" + r"ai-[A-Za-z0-9]{20,}", "AK" + r"IA[0-9A-Z]{16}", "-----BEGIN " + r"[A-Z ]*PRIVATE KEY-----",
    "xox" + r"[baprs]-[A-Za-z0-9-]{10,}", "AIza" + r"[0-9A-Za-z_-]{30,}",
    r"(?:[Aa][Pp][Ii][_-]?[Kk][Ee][Yy]|[Ss]ecret|SECRET|[Pp]assword|PASSWORD|[Tt]oken|TOKEN)\s*[:=]\s*['\"][^'\"\s]{12,}['\"]",
]))


def cmd_scan(dirs):
    dirs = dirs or [ROOT] + ([HUB_APP] if os.path.isdir(HUB_APP) else [])
    hits, scanned = [], 0
    for base in dirs:
        for p in tracked_files(base):
            try:
                text = open(os.path.join(base, p), encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue
            scanned += 1
            for kind, rx in (("email", EMAIL), ("phone", PHONE), ("secret", SECRET)):
                for m in rx.finditer(text):
                    hits.append({"file": os.path.join(base, p), "kind": kind, "match": m.group(0)[:6] + "…"})
    print(json.dumps({"status": "CLEAN" if not hits else "FOUND", "scanned_files": scanned, "roots": dirs,
                      "findings": len(hits), "hits": hits}, indent=2))
    return 0 if not hits else 1


def cmd_sums():
    lines = ["%s  %s" % (sha(p), p) for p in tracked_files()]
    with open(os.path.join(ROOT, SUMS), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("wrote %s (%d files)" % (SUMS, len(lines)))
    return 0


def cmd_check():
    bad, n = [], 0
    for line in open(os.path.join(ROOT, SUMS), encoding="utf-8"):
        if line.strip():
            digest, path = line.rstrip("\n").split("  ", 1)
            n += 1
            if not os.path.exists(os.path.join(ROOT, path)) or sha(path) != digest:
                bad.append(path)
    print(json.dumps({"status": "OK" if not bad else "MISMATCH", "files": n, "mismatches": bad}, indent=2))
    return 0 if not bad else 1


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "help"
    rest = argv[2:]
    if cmd == "status":
        return cmd_status()
    if cmd == "discern":
        return discerner.main(["discern.py"] + (rest or ["-"]))
    if cmd == "ask":
        if not rest:
            print("usage: run.py ask <prompt>"); return 2
        return cmd_ask(" ".join(rest))
    if cmd == "ledger-verify":
        return cosmos_ledger.main(["verify"])
    if cmd == "bridge-status":
        return cosmos_ledger.main(["bridge-status"])
    if cmd == "scan":
        return cmd_scan(rest)
    if cmd == "check":
        return cmd_check()
    if cmd == "sums":
        return cmd_sums()
    print(__doc__)
    return 0 if cmd in ("help", "-h", "--help") else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
