# caveman-hk

令 AI 永遠用 **繁體中文香港廣東話** 答你，同時用 **caveman 式壓縮** 大幅慳 token。

支援 **Claude Code**、**Codex**、**Antigravity** 同 **Cursor**。

## 目錄

- [Install](#install)
- [用法同模式](#用法同模式)
- [對比例子](#對比例子)
- [點樣慳 Token？](#點樣慳-token)
- [專案結構](#專案結構)
- [Credits & License](#credits--license)

## Install

<details>
<summary>Claude Code</summary>

```bash
claude plugin marketplace add le0u0/caveman-hk
claude plugin install caveman-hk@caveman-hk
```

</details>

<details>
<summary>Codex</summary>

```bash
codex plugin marketplace add le0u0/caveman-hk
codex plugin add caveman-hk@caveman-hk
```

</details>

<details>
<summary>Antigravity</summary>

```bash
agy plugin install https://github.com/le0u0/caveman-hk
```

</details>

<details>
<summary>Cursor</summary>

喺 Customize 揀 From GitHub Repository，輸入 `le0u0/caveman-hk`，然後安裝 `caveman-hk`。

</details>

## 用法同模式

每個設定由 **1 個長度 Level（二選一）** + **0 至 2 個 Add-on（自由疊加）** 組成：

| 類別 | 名稱 | 效果 |
| --- | --- | --- |
| **長度**（互斥） | `full` *(default)* | 簡潔繁體廣東話，最多 0–1 個語氣詞 |
| **長度**（互斥） | `ultra` | 極限慳 token，零語氣詞短句 fragment |
| **Add-on**（可疊加） | `diu` | 地道粵語粗口語法（中綴 `撚`、`鳩`、`閪`、`柒`、`仆街`、句尾 `啦屌`） |
| **Add-on**（可疊加） | `jfft` | JFFTone 潮語（`喂呀`、`師兄呀`、`firm`/`0 firm`、`0尊`/`0興`、`少 kick`、`唔建議`、`點部署`、`白卡`、`R.A.P.` 等） |

> `full` 同 `ultra` 唔可以同時用；`diu` 同 `jfft` 可以任意配搭（例如 `ultra + diu + jfft`、`full + diu`、`ultra + jfft`）。

### 指令

| 指令 | 作用 |
| --- | --- |
| `/caveman-hk [full\|ultra] [diu] [jfft]` | 即時切換今個 chat 嘅組合（用空格或 `+` 都得，例如 `/caveman-hk ultra+diu+jfft`） |
| `/caveman-hk init <combo>` | 寫入 1 行短 rule 到 global rule 檔（`GEMINI.md` / `CLAUDE.md` / `AGENTS.md`），令之後**每個 chat** 自動套用 |
| `/caveman-hk update` | 用平台原生 plugin CLI 更新至最新版本 |
| `stop caveman-hk` / `normal mode` | 暫時關閉 |

> **Auto-Clarity（自動清晰模式）**：遇上 security warning、破壞性指令（例如 `DROP TABLE`、`rm -rf`）或容易搞錯順序嘅步驟，會自動暫停壓縮、`diu` 同 `jfft`，用清晰繁體廣東話講明；Code、commit、PR 永遠保持正常乾淨英文。

## 對比例子

**「Should we deploy this PR now?」**

| 組合 | 回覆 |
| --- | --- |
| `full` | `Approach make sense。Deploy 前 double check edge case，費事出 bug 難 handle。` |
| `ultra` | `Approach OK。Check edge case 先 deploy，免出 bug。` |
| `full + diu` | `Approach 冇撚問題，但咪撚咁急 deploy。Check 撚晒啲 edge case 先，唔係 prod 仆晒街有排執。` |
| `ultra + diu` | `Approach OK，咪撚急 deploy。Check 撚晒 edge case 先，免仆街。` |
| `full + jfft` | `師兄呀，個 approach 算 firm，但未 check edge case 就 deploy？唔建議。Check 晒先啦，點部署？` |
| `ultra + diu + jfft` | `Approach firm，咪撚急 deploy。未 check edge case 0 firm，check 先師兄。` |

**「Why React component re-render?」**

| 組合 | 回覆 |
| --- | --- |
| `full` | `每次 render 開新 object ref，所以 re-render。包 useMemo。` |
| `ultra` | `新 object ref，re-render。用 useMemo。` |
| `ultra + diu` | `每次開新 object ref，re-render 到仆街。包 useMemo。` |
| `full + diu + jfft` | `喂呀師兄，每次 render 開新 object ref 好撚 kick，0 firm 呀梗係 re-render。不如包個 useMemo。` |

## 點樣慳 Token？

好多粵語專用字（例如 `嘅 / 喎 / 㗎 / 啫 / 喺 / 啲`）喺英文優先嘅 tokenizer 入面會拆成 **1–2 個 token**，如果就咁叫 AI 寫「長篇廣東話口語」，的確會比英文貴。`caveman-hk` 用 4 招反過嚟大幅慳 token：

1. **走晒開場白、客套話同總結**：唔再輸出 `"Sure! I'd be happy to help..."`、`「其實基本上總括而言，希望幫到你」` 呢類零資訊廢話。
2. **嚴控高 token 粵語語氣詞**：`full` 限 0–1 個語氣詞，`ultra` 零語氣詞、直接出重點 fragment。
3. **英文 Tech Terms 唔硬譯**：保留 `deploy`、`edge case`、`API`、`useMemo`（通常 1–2 tokens），比譯成中文更短、更準、更貼近香港人閱讀習慣。
4. **按需載入（Progressive Disclosure）**：主檔 [SKILL.md](skills/caveman-hk/SKILL.md) 精簡至不足 60 行；`DIU.md`、`JFFT.md`、`INIT.md`、`UPDATE.md` 只有開咗對應功能先會讀，減少 input context 消耗。

### 實例長度對比（問：「Why React component re-render?」）

| 模式 | 回覆示範 | 估計 Output Tokens |
| --- | --- | --- |
| **一般 AI 預設回覆** | *"Great question! Your React component is re-rendering because every time the parent renders, a new object reference is created inline, which causes React's shallow comparison to treat it as changed. To fix this, you can wrap the object in `useMemo` so the reference stays stable across renders. Hope that helps!"* | ~65 tokens |
| **`full`** | `每次 render 開新 object ref，所以 re-render。包 useMemo。` | ~18 tokens（慳 ~72%） |
| **`ultra`** | `新 object ref，re-render。用 useMemo。` | ~11 tokens（慳 ~83%） |

## 專案結構

```text
caveman-hk/
├── .antigravity-plugin/plugin.json     # Antigravity manifest
├── .claude-plugin/                     # Claude Code manifest + marketplace
├── .codex-plugin/plugin.json           # Codex manifest
├── .cursor-plugin/                     # Cursor manifest + marketplace
├── .github/
│   ├── workflows/release.yml           # repo-kit 自動 release workflow
│   ├── release-please-config.json      # 同步更新 4 個 plugin.json 版本號
│   └── release-please-manifest.json    # 目前版本 (1.0.0)
├── skills/caveman-hk/
│   ├── SKILL.md                        # 核心規則（full / ultra）
│   ├── DIU.md                          # diu 粵語粗口語法（按需載入）
│   ├── JFFT.md                         # jfft 詞彙同例子（按需載入）
│   ├── INIT.md                         # /caveman-hk init 流程
│   └── UPDATE.md                       # /caveman-hk update 流程
├── version.txt
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## Credits & License

- 靈感嚟自 [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)（獨立實作）。
- 自動版本與 Changelog 採用 [le0u0/repo-kit](https://github.com/le0u0/repo-kit)（`release-please`）。
- MIT © [le0u0](https://github.com/le0u0)
