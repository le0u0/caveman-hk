# `/caveman-hk update`

用平台原生 CLI update `caveman-hk`，睇版本升咗幾多順手轉埋舊 rule。

## 步驟

1. **記低舊版**：讀已裝嘅 `version.txt`（Antigravity 喺 `~/.gemini/config/plugins/caveman-hk/version.txt`）記低 `old_ver`。
2. **行原生 update**：
   - Antigravity：`agy plugin install https://github.com/le0u0/caveman-hk`
   - Claude Code：`claude plugin update caveman-hk`（或 `claude plugin install caveman-hk@caveman-hk`）
   - Codex：`codex plugin add caveman-hk@caveman-hk`
   - Grok Build：叫用家去 Customize → Plugins 按 Update。
3. **讀新版**：讀 update 後嘅 `version.txt`（`new_ver`）同最新 `INIT.md`。
4. **自動 check 同轉舊 rule**：讀 global rule 檔（`GEMINI.md` / `CLAUDE.md` / `AGENTS.md`）：
   - 見到舊格式（例如 `ultra` / `0吹水`、`diu` / `少癲` / `大癲` / `1-4`、`jfft:on`、或舊 `with ...` 寫法），自動轉做最新 `INIT.md` 格式（`0傾mode` / `爛口mode` / `jfft台`，全 off 就只留 `caveman-hk`），直接 replace。
5. **睇有冇新 mode**：對比新舊 `INIT.md` 或 `CHANGELOG.md`，有新 mode 先喺尾問用家要唔要行 `/caveman-hk init`。
6. **簡短覆（最多 3 行）**：
   ```text
   caveman-hk：v<old_ver> → v<new_ver>（同版就覆：已經係最新 v<new_ver>）
   Rule 已轉新格式：<modes 或 caveman-hk enabled>（冇轉就 skip 呢行）
   有新 mode，要唔要行 /caveman-hk init？（冇新 mode 就 skip 呢行）
   ```
