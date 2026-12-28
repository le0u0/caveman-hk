# `/caveman-hk update`

Update the installed `caveman-hk` plugin via the active host's native plugin CLI.

## Steps

1. **Detect active host** and run its update/reinstall command:
   - **Antigravity:** `agy plugin install https://github.com/le0u0/caveman-hk`
   - **Claude Code:** `claude plugin update caveman-hk` (or reinstall via `claude plugin install caveman-hk@caveman-hk`)
   - **Codex:** `codex plugin add caveman-hk@caveman-hk`
   - **Cursor:** Tell user to click Update on `caveman-hk` in Customize → Plugins.
2. **Confirm** the installed version in 1 line.
