# caveman-hk

令 AI 永遠用 **香港廣東話口語 + 中英夾雜** 答你，同時用 **caveman 式壓縮** 慳 token。

- **繁體母語優先**：永遠輸出繁體中文，易睇易明，唔會變簡體或書面語 / 普通話（用 `係/唔/冇/嘅`，唔用 `是/不/的`）
- **自然中英夾雜**：保留港人平時講嘅英文 tech/work terms（`deploy`, `edge case`, `double check`, `handle`, `bug`, `fix`）
- **慳 token**：直入答案，走晒客套話同 filler（`其實/基本上/老實講/希望幫到你`）
- **自由配搭**：長度 mode（`full` / `ultra`）可以任意疊加 `diu` 同 `jfft` add-on
- **跨平台**：支持 **Antigravity**、**Claude Code**、**Codex**

靈感嚟自 [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)（獨立 repo，MIT license）。

## 轉廣東話會唔會用多咗 token？

**直接答：長寫會，壓縮咗唔會（仲慳好多）。**

- 粵語專用字（好似 `嘅 / 喎 / 㗎 / 啫 / 喺 / 啲`）喺英文優先嘅 tokenizer 入面，可能 **1 個字 = 1–2 tokens**。
- 如果照講成篇口語（好多語氣詞 + filler），會貴過簡短英文。
- **點樣慳**：
  1. 走晒開場白、客套話、重複總結
  2. 減語氣詞（`full` 最多 0–1 個；`ultra` 零語氣詞）
  3. 英文 tech terms **唔翻譯**（`edge case` / `deploy` / `API` 通常平過譯做廣東話，又易明）
- 結果：**短版廣東話 + 中英夾雜** 比長篇英文或書面語慳好多 token。

## Modes（長度 + Add-on 自由配搭）

### 1. 長度 Level（二選一，唔可以同時開 `full` + `ultra`）

| Level | 風格 | 幾時用 |
|-------|------|--------|
| `full` *(default)* | 簡潔廣東話 + 中英夾雜，最多 0–1 個語氣詞 | 日常寫 code、debug、問嘢 |
| `ultra` | 極限慳 token，零語氣詞短句 | 趕時間、長對話慳 context |

### 2. Add-ons（可疊加，隨便配 `full` 或 `ultra`）

| Add-on | 風格 | 內容 |
|--------|------|------|
| `diu` | 地道粵語粗口（中綴用法） | 自然融入語法（`唔撚使`、`咪撚`、`寫撚錯`、`亂鳩改`、`隻閪 API`、`仆晒街`、`寫柒咗`） |
| `jfft` | JFFTone 潮語 | `喂呀`、`師兄呀`、`firm`/`0 firm`、`0尊`/`0興`/`0識`、`少癲`/`大癲`、`少 kick`、`唔建議`、`點部署`、`不如`、`張中和`、`白卡`、`有效果`、`R.A.P.`、`做埋俾你` |

### 切換指令

```text
/caveman-hk full
/caveman-hk ultra
/caveman-hk full diu
/caveman-hk ultra jfft
/caveman-hk ultra diu jfft
```

（用 `+` 亦得，例如 `/caveman-hk ultra+diu+jfft`。關閉：`stop caveman-hk` 或 `normal mode`。）

> 遇上 security warning 或破壞性指令（例如 `DROP TABLE`、`rm -rf`），會自動暫停壓縮 / `diu` / `jfft`，用清晰廣東話講清楚。Code、commit、PR 永遠保持正常乾淨英文。

### 對比例子

**「Should we deploy this PR now?」**

- `full`：`Approach make sense。Deploy 前 double check edge case，費事出 bug 難 handle。`
- `ultra`：`Approach OK。Check edge case 先 deploy，免出 bug。`
- `full + diu`：`Approach 冇撚問題，但咪撚咁急 deploy。Check 撚晒啲 edge case 先，唔係 prod 仆晒街有排執。`
- `ultra + diu`：`Approach OK，咪撚急 deploy。Check 撚晒 edge case 先，免仆街。`
- `full + jfft`：`師兄呀，個 approach 算 firm，但未 check edge case 就 deploy？唔建議。Check 晒先啦，點部署？`
- `ultra + jfft`：`Approach firm。未 check edge case deploy？唔建議。Check 先。`
- `ultra + diu + jfft`：`Approach firm，咪撚急 deploy。未 check edge case 0 firm，check 先師兄。`

**「Why React component re-render?」**

- `full`：`每次 render 開新 object ref，所以 re-render。包 useMemo。`
- `ultra`：`新 object ref，re-render。用 useMemo。`
- `ultra + diu`：`每次開新 object ref，re-render 到仆街。包 useMemo。`
- `full + diu + jfft`：`喂呀師兄，每次 render 開新 object ref 好撚 kick，0 firm 呀梗係 re-render。不如包個 useMemo。`

## 安裝（一行搞掂，唔使手動 clone / symlink）

自動偵測並安裝到本機嘅 Antigravity（AGY + `agy` CLI）、Claude Code、Codex：

```bash
curl -fsSL https://raw.githubusercontent.com/le0u0/caveman-hk/main/install.sh | bash
```

指定單一平台（`agy` / `claude` / `codex` / `all`）：

```bash
curl -fsSL https://raw.githubusercontent.com/le0u0/caveman-hk/main/install.sh | bash -s -- agy
```

## 更新

直接喺任何 chat 叫 agent 行：

```text
/caveman-hk update
```

或者喺 terminal 再行一次安裝指令（會自動覆蓋舊版並顯示版本號）。

## 點樣每個 chat 自動開你想要嘅組合？

唔使手動 copy & paste，直接喺 chat 叫 agent 行一次：

```text
/caveman-hk init ultra diu jfft
```

（換成任何有效組合，例如 `full`、`ultra`、`full diu`、`ultra jfft`。）

Agent 會自動幫你喺對應嘅 global rule 檔（`~/.gemini/GEMINI.md` / `~/.claude/CLAUDE.md` / `~/.codex/AGENTS.md`）加一句短 rule：

```markdown
- Always use `caveman-hk` skill with `ultra + diu + jfft` silently.
```

得一行，唔會塞爆 rule 檔，詳細規則由 agent 直接讀 `SKILL.md`。

## Repo Structure

```text
caveman-hk/
├── .github/
│   ├── workflows/release.yml           # repo-kit 自動 release workflow
│   ├── release-please-config.json      # 同步更新 plugin.json 版本號
│   └── release-please-manifest.json    # 目前版本 (1.0.0)
├── install.sh                          # 一行安裝 / 更新腳本
├── plugin.json                         # Plugin manifest
├── version.txt                         # 版本號
├── skills/
│   └── caveman-hk/
│       ├── SKILL.md                    # 核心規則（full / ultra）
│       ├── DIU.md                      # diu add-on 粵語粗口語法（按需載入）
│       ├── JFFT.md                     # jfft add-on 詞彙同例子（按需載入）
│       ├── INIT.md                     # /caveman-hk init 自動設定流程
│       └── UPDATE.md                   # /caveman-hk update 自動更新流程
├── CHANGELOG.md                        # 版本更新紀錄
├── LICENSE                             # MIT
└── README.md
```

## License

MIT © [le0u0](https://github.com/le0u0)
