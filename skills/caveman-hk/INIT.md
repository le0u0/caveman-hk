# `/caveman-hk init`

揀開邊幾個 mode（全 on/off），唔使記 combo。

## 步驟

1. **問用家開邊幾個 mode**（有 `ask_question` 就開 1 題 `is_multi_select: true`；冇就列 4 個選項等用家覆）：
   - `0傾mode`（最短重點直出）
   - `爛口mode`（香港粗口）
   - `jfft台`（JFFT feel）
   - 全部唔開（照用 default `caveman-hk`）
2. **搵返對應平台嘅 global rule 檔**：
   - Antigravity：`~/.gemini/GEMINI.md`
   - Claude Code：`~/.claude/CLAUDE.md`
   - Codex：`~/.codex/AGENTS.md`
   - Grok Build：印出下面嗰行 rule 叫用家貼入 Grok Build User Rules。
3. **寫入 1 行 rule**（冇檔就開新；已有 `caveman-hk` 行就直接 replace，否則加喺尾）：
   - **有開任何 mode：**
     ```markdown
     - Always use `caveman-hk` (`<已開 mode，用逗號隔開>`): read `caveman-hk` `SKILL.md` (and active `DIU.md` / `JFFT.md`) first, then reply in that style every turn.
     ```
   - **全部唔開：**
     ```markdown
     - Always use `caveman-hk`: read `caveman-hk` `SKILL.md` first, then reply in that style every turn.
     ```
   - 唔好將 `SKILL.md` 成份抄入 rule 檔。
4. **Check 多次確認**：讀返個 rule 檔確認得一行 `caveman-hk` 設定；全 off 就覆 `caveman-hk enabled`，有開 mode 就用新語氣 1 句確認。
