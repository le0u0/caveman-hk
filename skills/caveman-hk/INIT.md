# `/caveman-hk init`

Interactive step-by-step setup so users never need to memorize mode combos.

## Steps

1. **Ask 3 questions in order:** If the host provides a multi-choice tool (`ask_question`), present Q1–Q3 together; otherwise ask one question per turn (Q1 → wait → Q2 → wait → Q3):
   - **Q1 — 壓縮程度（Caveman length）:**
     - `full` — 簡潔廣東話，最多 0–1 個語氣詞
     - `ultra` — 最短重點，零語氣詞，唔塞括號長解釋
   - **Q2 — 開唔開 JFFT（`jfft`）？**
     - `on` — 開（師兄 / firm / 0尊 / 唔建議 / 點部署）
     - `off` — 唔開
   - **Q3 — 粗口程度（`diu` level）:**
     - `0` — 冇粗口
     - `1` — 輕度（成段間中 1 句點綴）
     - `2` — 中度（每 1–2 句自然中綴 + 句尾收尾）
     - `3` — 爆粗（句句有地道粗口，火力全開）
2. **Locate global rule file** for the active agent:
   - Antigravity: `~/.gemini/GEMINI.md`
   - Claude Code: `~/.claude/CLAUDE.md`
   - Codex: `~/.codex/AGENTS.md`
   - Cursor: output the single line below and tell the user to paste it into Cursor User Rules.
3. **Update rule file:**
   - Create the file (and parent directory) if missing.
   - Replace any existing `caveman-hk` line in place (otherwise append) with this single line:
     ```markdown
     - Always use `caveman-hk` (`length:<full|ultra>, jfft:<on|off>, diu:<0|1|2|3>`): read `caveman-hk` `SKILL.md` (and active `DIU.md` / `JFFT.md`) first, then reply in that style every turn.
     ```
   - Never copy the body of `SKILL.md` into the rule file.
4. **Verify & confirm:** Re-read the rule file to confirm it contains **exactly one** `caveman-hk` rule line matching the user's choices, then confirm in 1 line using the newly selected style.
