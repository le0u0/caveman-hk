# Changelog

所有重要改動都會記錄喺呢度。格式跟 [Keep a Changelog](https://keepachangelog.com/zh-TW/1.1.0/)，版本號跟 [Semantic Versioning](https://semver.org/)。

## [1.0.0] - 2026-12-28

### Added
- 核心 skill `caveman-hk`：永遠輸出繁體中文香港廣東話（中英夾雜）+ 慳 token 壓縮。
- 自由配搭模式：長度 level（`full` / `ultra`，二選一）+ 可疊加 add-on（`diu` 粵語粗口語法、`jfft` JFFTone 潮語）。
- 按需載入結構：`SKILL.md` 透過 pointer 分流至 `DIU.md`、`JFFT.md`、`INIT.md`、`UPDATE.md`。
- `/caveman-hk init <combo>`：自動寫入 1 行 global rule（Antigravity / Claude Code / Codex）。
- `install.sh` 一行安裝（無需手動 clone 或 symlink）同 `/caveman-hk update` 自動更新指令。
- 支援 `argument-hint` 提示文字同自動安全清晰模式（Auto-Clarity）。
