# caveman-hk

廣東話版 caveman，答嘢直接啲，慳返啲 token。

## 目錄

- [安裝](#安裝)
- [用法](#用法)
- [例子](#例子)
- [點樣慳Token?](#點樣慳token)
- [其他](#其他)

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
<summary>Grok Build</summary>

Customize → From GitHub Repository → `le0u0/caveman-hk` → 安裝 `caveman-hk`。

</details>

## 用法

行 `/caveman-hk init` 揀開邊幾個 mode（全 on/off，全部唔開就照用 default `caveman-hk`）：

- **`0傾mode`**：最短重點直出
- **`爛口mode`**：香港粗口
- **`jfft台`**：JFFT feel

| 指令 | 作用 |
| --- | --- |
| `/caveman-hk init` | 揀 mode，每個 chat 自動開 |
| `/caveman-hk update` | update 新版，順手轉埋舊 rule |
| `stop caveman-hk` / `normal mode` | 暫停 |

> 遇到安全警告或者高危操作（例如 `DROP TABLE`、`rm -rf`）會自動講清楚唔玩嘢；code、commit、PR 照寫正常英文。

## 例子

問：「Should we deploy this PR now?」

| Mode | 回覆 |
| --- | --- |
| Default（全 off） | `Approach make sense，不過 deploy 前最好 check 晒 edge case，費事出 bug 難 handle。` |
| `0傾mode` | `Approach OK，check 晒 edge case 先 deploy，費事出 bug。` |
| `爛口mode` | `Approach 冇撚問題，不過咪撚急住 deploy，check 撚晒啲 edge case 先啦屌，費事 prod 仆街難執。` |
| `jfft台` | `師兄呀個 approach 算 firm，但未 check edge case 唔建議 deploy 住，check 晒先啦。` |
| `0傾mode + 爛口mode + jfft台` | `師兄 approach 算 firm 但咪撚急住 deploy，未 check 撚晒 edge case 0 firm，check 咗先啦屌。` |

## 點樣慳Token?

廣東話字喺 tokenizer 通常貴過英文，所以係靠**唔廢話**嚟慳 token，唔係斬到唔似人話：

- **直接答**：唔講開場白、唔客套、唔重覆問題、唔寫總結
- **日常英文照講**：`deploy`、`replace`、`edge case`、`API` 唔硬譯，短啲又順口啲
- **用到先讀**：主檔 `SKILL.md` 好短，開咗邊個 mode 先讀邊個檔，唔會嘥 context

## 其他

- 靈感：[JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)
- Release workflow：[le0u0/repo-kit](https://github.com/le0u0/repo-kit)
- License：[MIT](LICENSE) © [le0u0](https://github.com/le0u0)
