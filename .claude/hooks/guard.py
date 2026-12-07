#!/usr/bin/env python3
"""Safety guard for the AI Impact Lab starter kit.

Runs before Claude Code uses a tool. Blocks:
  - anything that touches data/real/ (real personal data never enters the build)
  - reading or printing .env (the API key stays out of the conversation)
  - committing .env

Exit code 2 blocks the tool call and shows the message to Claude.
"""
import json
import re
import sys

try:
    event = json.load(sys.stdin)
except Exception:
    sys.exit(0)

tool = event.get("tool_name", "")
inp = event.get("tool_input", {}) or {}

# Collect every string the tool call carries (paths, patterns, commands).
texts = [str(v) for v in inp.values() if isinstance(v, (str, int, float))]
blob = "\n".join(texts).replace("\\", "/")


def block(msg):
    print(msg, file=sys.stderr)
    sys.exit(2)


if re.search(r"(^|[\s/'\"=])data/real(/|\b)", blob):
    block("Blocked by the kit's safety hook: data/real/ holds real data and stays out of the build. "
          "Use synthetic or anonymised data in seed/ instead, as your readiness verdict says.")

# .env but not .env.example
env_ref = re.search(r"(^|[\s/'\"=<])\.env(?![\w.-])", blob)
if env_ref:
    if tool == "Bash":
        cmd = inp.get("command", "")
        if re.search(r"\b(cat|less|more|head|tail|type|bat|grep|sed|awk|printenv|source|xxd|od)\b", cmd) \
                or re.search(r"\bgit\s+(add|commit)\b", cmd) and re.search(r"(-f|--force)", cmd):
            block("Blocked by the kit's safety hook: .env holds your API key. "
                  "Don't read, copy or force-add it. Code should read the key from the environment.")
    elif tool in ("Read", "Edit", "Write", "MultiEdit", "Grep"):
        block("Blocked by the kit's safety hook: .env holds your API key and stays out of the conversation. "
              "Edit .env yourself in a text editor.")

sys.exit(0)
