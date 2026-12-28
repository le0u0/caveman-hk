# `/caveman-hk init <combo>`

Configure the running agent to always apply `caveman-hk` in every chat.

## Steps

1. **Validate `<combo>`:** Must contain at most one length level (`full` default, or `ultra`) and optional add-ons (`diu`, `jfft`). Reject `full` + `ultra` together and ask user to pick one. Format normalized combo with ` + ` (e.g. `ultra + diu + jfft`).
2. **Locate global rule file** for the active agent:
   - Antigravity: `~/.gemini/GEMINI.md`
   - Claude Code: `~/.claude/CLAUDE.md`
   - Codex: `~/.codex/AGENTS.md`
3. **Update rule file:**
   - Create the file (and parent directory) if missing.
   - If a line referencing `caveman-hk` already exists, replace it in place; otherwise append this single line:
     ```markdown
     - Always use `caveman-hk` (`<combo>`): read `caveman-hk` `SKILL.md` (and active `DIU.md` / `JFFT.md`) first, then reply in that style every turn.
     ```
   - Never copy the body of `SKILL.md` into the rule file.
4. **Verify & confirm:** Re-read the rule file to confirm it contains **exactly one** `caveman-hk` rule line matching `<combo>`, then confirm completion in 1 line.
