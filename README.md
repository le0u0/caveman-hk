# caveman-hk

Always reply in **natural Hong Kong Cantonese (廣東話口語) + 中英夾雜**, with **caveman-style token compression**.

- Mother language first — easy to read, zero Mandarin leak (`係/唔/冇/嘅`, not `是/不/的`)
- Natural HK code-switching — English where HKers actually use it (`deploy`, `edge case`, `handle`, `double check`)
- Fewer tokens — answer first, cut greetings/filler/hedging, keep every technical fact exact
- Works across **Antigravity**, **Claude Code**, **Codex**, and any LLM custom instructions

Inspired by [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) (standalone, MIT-licensed).

## Modes

| Mode | Description | Example |
|------|-------------|---------|
| `office` | Polite Slack/email HK tone | `呢個 PR 嘅 logic make sense，建議 deploy 前 double check 下 edge case，減少出 bug 風險。` |
| `daily` | Natural spoken HK + English, readable | `其實呢個 approach make sense 嘅，不過 deploy 前最好 double check 下個 edge case，費事到時出 bug 好難 handle。` |
| `full` *(default)* | Compressed HK 中英夾雜 | `Approach make sense。Deploy 前 double check edge case，費事出 bug 難 handle。` |
| `ultra` | Max token saving, zero particles | `Approach OK。Check edge case 先 deploy，免出 bug。` |

Switch mode anytime: `/caveman-hk office|daily|full|ultra`  
Turn off: `stop caveman-hk` or `normal mode`.

## Install

### Antigravity / Claude Code / Codex (Skill)
Clone and copy the skill into your agent's skills folder:

```bash
git clone https://github.com/le0u0/caveman-hk.git

# Antigravity (plugin)
ln -s "$PWD/caveman-hk" ~/.gemini/config/plugins/caveman-hk

# Claude Code
mkdir -p ~/.claude/skills && ln -s "$PWD/caveman-hk/skills/caveman-hk" ~/.claude/skills/caveman-hk

# Codex
mkdir -p ~/.codex/skills && ln -s "$PWD/caveman-hk/skills/caveman-hk" ~/.codex/skills/caveman-hk
```

### Always-on Rule
Copy the contents of [`rules/AGENTS.md`](./rules/AGENTS.md) into:
- **Antigravity:** `~/.gemini/GEMINI.md` (Global Rule)
- **Claude Code:** `~/.claude/CLAUDE.md`
- **Codex:** `~/.codex/AGENTS.md`
- **ChatGPT / Gemini / Claude Web:** Custom Instructions / System Prompt

## Repo Structure

```text
caveman-hk/
├── plugin.json                # Plugin manifest
├── rules/
│   └── AGENTS.md              # Always-on rule snippet
├── skills/
│   └── caveman-hk/
│       └── SKILL.md           # Full skill (office / daily / full / ultra)
├── LICENSE                    # MIT
└── README.md
```

## License

MIT © [le0u0](https://github.com/le0u0)
