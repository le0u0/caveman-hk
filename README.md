# caveman-hk

繁體香港廣東話 + caveman 式壓縮，慳 token 兼睇得舒服。

支援 Claude Code、Codex、Antigravity、Cursor。

## 目錄

- [安裝](#安裝)
- [用法](#用法)
- [例子](#例子)
- [慳 Token 原理](#慳-token-原理)
- [鳴謝同授權](#鳴謝同授權)

## 安裝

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

Customize → From GitHub Repository → `le0u0/caveman-hk` → 安裝 `caveman-hk`。

</details>

## 用法

**1 個長度（互斥）** + **0–2 個 Add-on（可疊加）**：

| 類型 | 名稱 | 效果 |
| --- | --- | --- |
| 長度 | `full` *(預設)* | 簡潔廣東話，最多 0–1 個語氣詞 |
| 長度 | `ultra` | 最短重點，零語氣詞 |
| Add-on | `diu` | 粵語粗口（`唔撚使`、`咪撚`、`隻閪 API`、`啦屌`） |
| Add-on | `jfft` | JFFT 潮語（`喂呀`、`師兄呀`、`firm`、`0尊`、`少 kick`、`唔建議`、`點部署`） |

| 指令 | 作用 |
| --- | --- |
| `/caveman-hk [full\|ultra] [diu] [jfft]` | 切換組合（空格或 `+` 都得，如 `/caveman-hk ultra+diu+jfft`） |
| `/caveman-hk init <combo>` | 寫入 1 行 global rule，每個 chat 自動開 |
| `/caveman-hk update` | 更新至最新版 |
| `stop caveman-hk` / `normal mode` | 暫停 |

> 遇上安全警告或破壞性指令（`DROP TABLE`、`rm -rf`）會自動轉返清晰完整廣東話；code、commit、PR 一律正常英文。

## 例子

**問：「Should we deploy this PR now?」**

| 組合 | 回覆 |
| --- | --- |
| `full` | `Approach make sense。Deploy 前 double check edge case，費事出 bug 難 handle。` |
| `ultra` | `Approach OK。Check edge case 先 deploy，免出 bug。` |
| `ultra + diu` | `Approach OK，咪撚急 deploy。Check 撚晒 edge case 先，免仆街。` |
| `full + jfft` | `師兄呀，個 approach 算 firm，但未 check edge case 就 deploy？唔建議。Check 晒先啦，點部署？` |
| `ultra + diu + jfft` | `Approach firm，咪撚急 deploy。未 check edge case 0 firm，check 先師兄。` |

## 慳 Token 原理

粵語專用字（`嘅/喎/㗎/喺/啲`）喺 tokenizer 通常 1 字 = 1–2 tokens，長講口語反而貴。呢個 plugin 靠 4 點慳：

- **走廢話**：唔講開場白、客套話、重複總結
- **減語氣詞**：`full` 限 0–1 個，`ultra` 零語氣詞
- **保留英文 tech terms**：`deploy`、`edge case`、`API` 唔硬譯，更短更自然
- **按需載入**：主檔 `SKILL.md` 不足 60 行，`diu` / `jfft` / `init` / `update` 用到先讀，減 input context

## 鳴謝同授權

- 靈感：[JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)
- Release workflow：[le0u0/repo-kit](https://github.com/le0u0/repo-kit)
- 授權：[MIT](LICENSE) © [le0u0](https://github.com/le0u0)
