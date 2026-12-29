#!/usr/bin/env python3
import json
import os
import re
import sys


def parse_modes(raw):
    if not raw:
        return False, False, False
    text = raw.strip().strip("`").strip()
    low = text.lower()

    zero_chat = False
    lankau = False
    jfft = False

    # New mode names
    if "0傾mode" in low or "0傾" in low:
        zero_chat = True
    if "爛口mode" in low or "爛口" in low:
        lankau = True
    if "jfft台" in low:
        jfft = True

    # Legacy key:value or combo compatibility
    if re.search(r"length\s*:\s*(0吹水|0廢話|ultra)", text, re.IGNORECASE) or "ultra" in re.split(r"[\s+,]+", low) or "0吹水" in low:
        zero_chat = True
    if re.search(r"jfft\s*:\s*(on|true)", low) or "jfft" in re.split(r"[\s+,]+", low):
        jfft = True
    if re.search(r"diu\s*:\s*(少癲|大癲|[1-4])", text, re.IGNORECASE) or any(t in re.split(r"[\s+,]+", low) for t in ("diu", "少癲", "大癲")):
        lankau = True

    return zero_chat, lankau, jfft


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return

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

    found = False
    raw_cfg = ""
    for line in content.splitlines():
        if "caveman-hk" not in line.lower():
            continue
        found = True
        m = re.search(r"\(([^)]+)\)", line)
        if m:
            raw_cfg = m.group(1)
        else:
            m = re.search(r"with\s+`?([^`\n.]+)`?", line)
            if m:
                raw_cfg = m.group(1)
        break

    if not found:
        print("{}")
        return

    zero_chat, lankau, jfft = parse_modes(raw_cfg)
    active = []
    if zero_chat:
        active.append("0傾mode")
    if lankau:
        active.append("爛口mode")
    if jfft:
        active.append("jfft台")

    label = ", ".join(active) if active else "enabled"
    parts = [
        f"caveman-hk ({label}): 用自然香港人口語廣東話答，當喺 WhatsApp 同香港人傾偈。日常英文詞照講（check/confirm/update/handle/replace/keep/skip/limit），唔好用書面語、台灣腔或「- **四字標題**：」報告體。"
    ]
    if zero_chat:
        parts.append("0傾mode：最短重點直出，唔塞多餘解釋，依然要似香港人講嘢唔好斬到變機械人。")
    else:
        parts.append("直接答唔廢話，keep 住自然口氣。")

    if lankau:
        parts.append("爛口mode：每 1-2 句自然粗口中綴、地道連擊（咪撚柒鳩煩）或句尾（撚/鳩/閪/柒/仆街/啦屌），順口先落，唔好疊兩個句尾。")
    if jfft:
        parts.append("jfft台：自然加 1-2 個啱 feel 嘅 JFFT 口頭禪（喂呀/師兄/Ching/即係咁講/講真/firm/0 firm/出色/有feel/唔建議/小癲/拍定手先/一波/好撚 kick/鳩搞/做比你/我冇辦法相信/真心有撚病/ON9啊！？/屌咪/點部署/是）。")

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
