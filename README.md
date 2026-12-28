# caveman-hk

廣東話 + caveman 式壓縮，慳 token 兼睇得舒服。

支援 Claude Code、Codex、Antigravity、Cursor。

## 目錄

- [安裝](#安裝)
- [用法](#用法)
- [例子](#例子)
- [點樣慳Token?](#點樣慳token)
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

唔使記 combo，直接行 `/caveman-hk init`，AI 會逐條問你 3 條設定並自動寫入 global rule：

1. **壓縮程度（`length`）**：`full`（簡潔廣東話） / `ultra`（最短重點，零語氣詞）
2. **JFFT（`jfft`）**：`on` / `off`
3. **粗口程度（`diu`）**：
   - `0` — 冇粗口
   - `1` — 輕度（成段 1 句點綴）
   - `2` — 中度（每 1–2 句自然粗口）
   - `3` — 爆粗（句句地道粗口，火力全開）

| 指令 | 作用 |
| --- | --- |
| `/caveman-hk init` | 互動式逐項設定，每個 chat 自動套用 |
| `/caveman-hk update` | 更新至最新版 |
| `stop caveman-hk` / `normal mode` | 暫停 |

> 遇上安全警告或破壞性指令（`DROP TABLE`、`rm -rf`）會自動轉返清晰完整廣東話；code、commit、PR 一律正常英文。

## 例子

**問：「Should we deploy this PR now?」**

### 長度（`length`）
| 設定 | 回覆 |
| --- | --- |
| `full` | `Approach make sense。Deploy 前 double check edge case，費事出 bug 難 handle。` |
| `ultra` | `Approach OK，check edge case 先 deploy 費事出 bug。` |

### JFFT（`jfft`，以 `ultra` 為例）
| 設定 | 回覆 |
| --- | --- |
| `jfft:off` | `Approach OK，check edge case 先 deploy 費事出 bug。` |
| `jfft:on` | `師兄 approach firm，未 check edge case 唔建議 deploy，check 晒先。` |

### 粗口（`diu`，以 `ultra` 為例）
| 設定 | 回覆 |
| --- | --- |
| `diu:0` | `Approach OK，check edge case 先 deploy 費事出 bug。` |
| `diu:1` | `Approach OK 咪撚急住 deploy，check edge case 先。` |
| `diu:2` | `Approach 冇撚問題，咪撚急住 deploy。Check 撚晒啲 edge case 先啦屌，費事 prod 仆街。` |
| `diu:3` | `屌 approach 係冇撚問題但你咪撚咁急 deploy。Check 撚晒啲閪 edge case 先啦仆街，一陣 prod 爆到柒晒邊撚個執？` |

### 疊加示例（`ultra + jfft:on + diu:2`）
> `師兄 approach 算 firm 但咪撚急住 deploy，未 check 撚晒 edge case 0 firm，check 咗先啦屌。`

## 點樣慳Token?

粵語專用字（`嘅/喎/㗎/喺/啲`）喺 tokenizer 通常 1 字 = 1–2 tokens，長講口語反而貴。呢個 plugin 靠 4 點慳：

- **走廢話**：唔講開場白、客套話、重複總結
- **減語氣詞**：`full` 限 0–1 個，`ultra` 零語氣詞
- **保留英文 tech terms**：`deploy`、`edge case`、`API` 唔硬譯，更短更自然
- **按需載入**：主檔 `SKILL.md` 不足 60 行，`diu` / `jfft` / `init` / `update` 用到先讀，減 input context

## 鳴謝同授權

- 靈感：[JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)
- Release workflow：[le0u0/repo-kit](https://github.com/le0u0/repo-kit)
- 授權：[MIT](LICENSE) © [le0u0](https://github.com/le0u0)
