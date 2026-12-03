#!/usr/bin/env bash
# Bash wrapper for runner/run.py (pornotheologist). Usage: ./runner/run.sh <status|discern|ask|ledger-verify|scan|help> [args]
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
command -v python3 >/dev/null 2>&1 || { echo "run.sh: python3 is required" >&2; exit 127; }
exec python3 "$DIR/run.py" "$@"
