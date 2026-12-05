"""Adapt the shared nerd-fde guard decisions to Codex PreToolUse."""

import json
from pathlib import Path
import sys

# Python isolated mode omits the script directory from the import path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from guard import decide


def main():
    try:
        decision = decide(json.load(sys.stdin))
    except Exception:
        return

    if decision is None:
        return

    action, reason = decision
    if action == "ask":
        reason = "nerd-fde requires confirmation. Run this git command yourself after review."

    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason,
    }}))


if __name__ == "__main__":
    main()
