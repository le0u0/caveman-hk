#!/usr/bin/env python3
import json
import os
import re
import sys


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return

    # Only inject once at the start of each user turn
    if payload.get("invocationNum", 0) != 0:
        print("{}")
        return

    last_input = (payload.get("lastUserInput") or "").lower()
    if "stop caveman-hk" in last_input or "normal mode" in last_input:
        print("{}")
        return

    rule_path = os.path.expanduser("~/.gemini/GEMINI.md")
    if not os.path.isfile(rule_path):
        print("{}")
        return

    try:
        with open(rule_path, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception:
        print("{}")
        return

    combo = None
    for line in content.splitlines():
        if "caveman-hk" not in line.lower():
            continue
        m = re.search(r"\(([^)]+)\)", line)
        if m:
            combo = m.group(1).strip().strip("`").strip()
            break
        m = re.search(r"with\s+`?([a-zA-Z0-9_+ ]+?)`?(?:\s+silently|\s*$|\.)", line)
        if m:
            combo = m.group(1).strip().strip("`").strip()
            break
        combo = "full"
        break

    if not combo:
        print("{}")
        return

    tokens = {t.strip().lower() for t in re.split(r"[\s+]+", combo) if t.strip()}
    length = "ultra" if "ultra" in tokens else "full"

    parts = [f"caveman-hk active ({combo}): Traditional Chinese HK Cantonese, no Mandarin."]
    if length == "ultra":
        parts.append("Ultra-short fragments, zero particles, cut parenthetical detail dumps.")
    else:
        parts.append("Direct HK Cantonese, max 0-1 particle.")

    if "diu" in tokens:
        parts.append("diu: natural infixes (check 撚晒/咪撚/隻閪/啦屌), never 過撚晒; keep tone at start & end.")
    if "jfft" in tokens:
        parts.append("jfft: weave 1-2 natural JFFT terms (師兄/firm/0 firm/唔建議/少 kick/點部署) at start & end.")

    out = {
        "injectSteps": [
            {
                "systemMessage": {
                    "systemMessage": " ".join(parts)
                }
            }
        ],
        "terminationBehavior": ""
    }
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
