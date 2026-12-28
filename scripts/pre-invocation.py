#!/usr/bin/env python3
import json
import os
import re
import sys


def parse_settings(raw):
    text = raw.strip().strip("`").strip().lower()
    length = "full"
    jfft = False
    diu = 0

    if "length:" in text or "jfft:" in text or "diu:" in text:
        m_len = re.search(r"length\s*:\s*(full|ultra)", text)
        if m_len:
            length = m_len.group(1)
        m_jfft = re.search(r"jfft\s*:\s*(on|off|true|false)", text)
        if m_jfft:
            jfft = m_jfft.group(1) in ("on", "true")
        m_diu = re.search(r"diu\s*:\s*([0-3])", text)
        if m_diu:
            diu = int(m_diu.group(1))
    else:
        # Backward compatibility with legacy combo syntax (e.g. "ultra + diu + jfft")
        tokens = {t.strip() for t in re.split(r"[\s+,]+", text) if t.strip()}
        if "ultra" in tokens:
            length = "ultra"
        if "jfft" in tokens:
            jfft = True
        if "diu" in tokens:
            diu = 1

    return length, jfft, diu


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

    raw_cfg = None
    for line in content.splitlines():
        if "caveman-hk" not in line.lower():
            continue
        m = re.search(r"\(([^)]+)\)", line)
        if m:
            raw_cfg = m.group(1)
            break
        m = re.search(r"with\s+`?([a-zA-Z0-9_+:, ]+?)`?(?:\s+silently|\s*$|\.)", line)
        if m:
            raw_cfg = m.group(1)
            break
        raw_cfg = "length:full, jfft:off, diu:0"
        break

    if not raw_cfg:
        print("{}")
        return

    length, jfft, diu = parse_settings(raw_cfg)
    summary = f"length:{length}, jfft:{'on' if jfft else 'off'}, diu:{diu}"

    parts = [f"caveman-hk active ({summary}): Traditional Chinese spoken HK Cantonese (use 費事/唔係/搞到/唔使, never Mandarin or literary 免/以免/導致); flow like HK WhatsApp/Slack without choppy comma spam."]
    if length == "ultra":
        parts.append("Ultra-short fragments, zero particles, cut parenthetical detail dumps.")
    else:
        parts.append("Direct HK Cantonese, max 0-1 particle.")

    if diu == 1:
        parts.append("diu:1 (light): 1 natural infix (check 撚晒/咪撚), never 過撚晒, max 1 infix per clause; only use 啦屌 for frustration/urging.")
    elif diu == 2:
        parts.append("diu:2 (medium): natural HK swearing every 1-2 clauses (撚/鳩/閪/柒/仆街), never 過撚晒, max 1 infix per clause; only use 啦屌 for frustration/urging, never stack two endings.")
    elif diu == 3:
        parts.append("diu:3 (heavy): authentic HK swearing in every clause/bullet (infixes 撚/鳩 + modifiers 閪/柒 + endings 啦屌/仆街 when fitting), never 過撚晒, max 1 infix per clause, never stack two endings.")

    if jfft:
        parts.append("jfft:on: blend 1-2 fitting JFFT terms (師兄/firm/0 firm/唔建議/少 kick/點部署) naturally without stacking onto a diu ending.")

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
