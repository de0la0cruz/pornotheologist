#!/usr/bin/env python3
"""Pornotheologist Discerner agent — decides which knowledge files need a write-forward update.

Input: any message / activity / response text. Output: JSON listing target files and why.
Engines: local Ollama (http://127.0.0.1:11434) -> deterministic rule-based fallback (always available,
zero dependencies). With --discerner the input is ALSO filed as an event with the GbotAR0 Discerner
(http://127.0.0.1:8795/discern), whose labels/routes are attached (note: the Discerner service files the
event in its own inbox, so it is opt-in). This script itself never edits files.

Usage:
  python3 discern.py "text ..."          python3 discern.py --rules-only "text"
  python3 discern.py --discerner "text"  (also file with the GbotAR0 Discerner)
  echo "text" | python3 discern.py -     Env: OLLAMA_HOST, OLLAMA_MODEL, DISCERNER_URL, DISCERN_TIMEOUT
"""
import json
import os
import re
import sys
import urllib.request

OLLAMA = (os.environ.get("OLLAMA_HOST") or "http://127.0.0.1:11434").rstrip("/")
DISCERNER = os.environ.get("DISCERNER_URL", "http://127.0.0.1:8795/discern")
TIMEOUT = float(os.environ.get("DISCERN_TIMEOUT", "45"))
TARGETS = ["MASTER_TASK_LIST.md", "SOP.md", "MEMORY.md", "SOUL.md", "MODUS_OPERANDI.md",
           "CONTEXT_DUMP.md", "ledger/cosmos_chain.jsonl"]
MAX_FILES = 8

RULES = [
    ("MASTER_TASK_LIST.md", r"(?i)\b(task|todo|queue[d]?|roadmap|priority|GM-\d+|build|make|create|draft|finish|pending|blocked|done|next)\b",
     "introduces, changes or completes a task"),
    ("SOP.md", r"\b(procedure|process|step|workflow|always|every time|whenever|rule|scan|checklist|how to|parity|sync)\b",
     "states or changes a procedure"),
    ("MEMORY.md", r"\b(remember|decid\w*|from now on|handle|account|prefer\w*|standing|series|instead|switch|routine)\b|@\w+",
     "records a standing decision, handle or preference"),
    ("SOUL.md", r"\b(philosoph\w*|soul|identity|values?|pure|grotesque|elevated|deconstruct\w*|post-?postmodern|art|boundar\w*)\b",
     "touches identity, philosophy or boundaries"),
    ("MODUS_OPERANDI.md", r"\b(platforms?|cross-?platform|x|facebook|instagram|bluesky|threads|youtube|spotify|apple|podcast|cadence|daily|weekly|scope|post(ing)?)\b",
     "changes operating scope, platforms or cadence"),
]


def rules(text):
    t = text.lower()
    out = []
    for f, rx, why in RULES:
        hits = sorted(set(m.group(0) for m in re.finditer(rx, t)))
        if hits:
            out.append({"file": f, "why": why, "signals": hits[:8]})
    if text.strip():
        out.append({"file": "CONTEXT_DUMP.md", "why": "every substantive input extends the context record", "signals": []})
        out.append({"file": "ledger/cosmos_chain.jsonl", "why": "every real action/input is logged as one dated block", "signals": []})
    return out


def _post(url, payload):
    req = urllib.request.Request(url, json.dumps(payload).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=TIMEOUT))


def via_discerner(text):
    r = _post(DISCERNER, {"app": "pornotheologist", "text": text, "targets": TARGETS})
    keep = ("status", "eventId", "method", "fallbackReason", "labels", "routes", "updates", "model")
    return {k: r[k] for k in keep if k in r}


def _model():
    if os.environ.get("OLLAMA_MODEL"):
        return os.environ["OLLAMA_MODEL"]
    names = [m["name"] for m in json.load(urllib.request.urlopen(OLLAMA + "/api/tags", timeout=5)).get("models", [])]
    if not names:
        raise ValueError("no ollama models installed")
    for pat in ("qwen2.5:7b", "qwen2.5:3b", "qwen2.5:1.5b", "qwen3", "llama3", "mistral", "qwen2.5"):
        for n in names:
            if n.lower().startswith(pat):
                return n
    return names[0]


def via_ollama(text):
    prompt = ("You are the discerner for the 'pornotheologist' app. Given the input below, decide which of these files "
              "need a write-forward update: %s. Reply ONLY with JSON: {\"updates\":[{\"file\":...,\"why\":...}]}.\n\nINPUT:\n%s"
              % (", ".join(TARGETS), text[:6000]))
    out = _post(OLLAMA + "/api/generate", {"model": _model(), "prompt": prompt, "stream": False, "format": "json"})
    upd = json.loads(out.get("response") or "{}").get("updates")
    if not isinstance(upd, list):
        raise ValueError("unexpected ollama response")
    return [u for u in upd if isinstance(u, dict) and u.get("file") in TARGETS]


def discern(text, rules_only=False, use_discerner=False):
    tried, result = [], None
    if not rules_only:
        try:
            upd = via_ollama(text)
            if upd:
                result = {"engine": "ollama", "updates": upd[:MAX_FILES]}
            else:
                tried.append({"engine": "ollama", "error": "no valid targets returned"})
        except Exception as e:
            tried.append({"engine": "ollama", "error": str(e)[:120]})
    if result is None:
        result = {"engine": "rules", "updates": rules(text)[:MAX_FILES],
                  "note": "deterministic fallback" if tried else "rules-only"}
    result["tried"] = tried
    if use_discerner:
        try:
            result["discerner"] = via_discerner(text)
        except Exception as e:
            result["discerner"] = {"status": "offline", "error": str(e)[:120]}
    return result


def main(argv):
    rules_only = "--rules-only" in argv
    use_disc = "--discerner" in argv
    args = [a for a in argv[1:] if a not in ("--rules-only", "--discerner")]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__); return 2
    text = sys.stdin.read() if args == ["-"] else " ".join(args)
    r = discern(text, rules_only, use_disc)
    r["input_chars"] = len(text)
    r["max_files_per_input"] = MAX_FILES
    print(json.dumps(r, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
