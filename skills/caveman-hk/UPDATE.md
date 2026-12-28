# `/caveman-hk update`

Update the installed `caveman-hk` plugin/skill from GitHub (`le0u0/caveman-hk`) without cloning the repo.

## Steps

1. **Read current version** from the installed `version.txt` (if present):
   - Antigravity: `~/.gemini/config/plugins/caveman-hk/version.txt`
   - Claude Code: `~/.claude/skills/caveman-hk/version.txt`
   - Codex: `~/.codex/skills/caveman-hk/version.txt`
2. **Run installer** to fetch the latest release from GitHub and overwrite installed copies cleanly:
   ```bash
   curl -fsSL https://raw.githubusercontent.com/le0u0/caveman-hk/main/install.sh | bash
   ```
3. **Verify & report:** Re-read `version.txt` and report `old -> new` (or `already up to date (vX.Y.Z)`) in 1 line.
