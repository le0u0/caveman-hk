# Changelog

所有重要改動都會記錄喺呢度。格式跟 [Keep a Changelog](https://keepachangelog.com/zh-TW/1.1.0/)，版本號跟 [Semantic Versioning](https://semver.org/)。

## [1.4.0](https://github.com/le0u0/caveman-hk/compare/v1.3.0...v1.4.0) (2026-12-29)


### Features

* add 有feel to jfft台 ([f049e3b](https://github.com/le0u0/caveman-hk/commit/f049e3bdb46170c2b79e48d3cbbe832df820151f))

## [1.3.0](https://github.com/le0u0/caveman-hk/compare/v1.2.0...v1.3.0) (2026-12-29)


### Features

* expand jfft台 catchphrases and fix 小癲 spelling ([6d4d2d3](https://github.com/le0u0/caveman-hk/commit/6d4d2d320f9e25756ff64fba0142f558ef1c96dc))

## [1.2.0](https://github.com/le0u0/caveman-hk/compare/v1.1.0...v1.2.0) (2026-12-29)


### Features

* simplify to 3 on/off modes (0傾mode, 爛口mode, jfft台), rewrite in natural HK Cantonese, and upgrade update flow ([bd6132f](https://github.com/le0u0/caveman-hk/commit/bd6132fa57dbc1033bb8b525495aa59fdb116e2c))

## [1.1.0](https://github.com/le0u0/caveman-hk/compare/v1.0.1...v1.1.0) (2026-12-28)


### Features

* add interactive /caveman-hk init wizard, diu 0-3 levels, and smoother Cantonese rules ([b059a57](https://github.com/le0u0/caveman-hk/commit/b059a572e4398209f4c0a91c123fc11eae9922fe))

## [1.0.1](https://github.com/le0u0/caveman-hk/compare/v1.0.0...v1.0.1) (2026-12-28)


### Bug Fixes

* enforce combo loading in init rule, tighten ultra/diu grammar, and add PreInvocation anti-drift hook ([6137333](https://github.com/le0u0/caveman-hk/commit/61373333aaf5a6d283ad2c0799688928f561dc67))

## 1.0.0 (2026-12-28)


### Features

* composable modes (full/ultra + diu/jfft), init command, and Cantonese README ([cd7ae99](https://github.com/le0u0/caveman-hk/commit/cd7ae99a4463052b18c7128b9fb8887621f0b953))
* initial caveman-hk plugin and multi-agent skill ([f717c95](https://github.com/le0u0/caveman-hk/commit/f717c9537ad5130b7cc1fcc648d0cace13a324cf))
* release 1.0.0 with repo-kit workflow, install.sh, and /caveman-hk update ([a12764c](https://github.com/le0u0/caveman-hk/commit/a12764c05139dfe13408fbff6c10addfea7a688d))


### Miscellaneous Chores

* trigger v1.0.0 release ([6b4111c](https://github.com/le0u0/caveman-hk/commit/6b4111c338fafbfe6b64d2884b0d38c32cc107f1))

## [1.0.0] - 2026-12-28

### Added
- 核心 skill `caveman-hk`：永遠輸出繁體中文香港廣東話 + 慳 token 壓縮。
- 自由配搭模式：長度 level（`full` / `ultra`，二選一）+ 可疊加 add-on（`diu` 粵語粗口語法、`jfft` JFFTone 潮語）。
- 按需載入結構：`SKILL.md` 透過 pointer 分流至 `DIU.md`、`JFFT.md`、`INIT.md`、`UPDATE.md`。
- `/caveman-hk init <combo>`：自動寫入 1 行 global rule（Antigravity / Claude Code / Codex）。
- 支援多平台原生 plugin 安裝（Antigravity、Claude Code、Codex、Cursor）同 `/caveman-hk update` 更新指令。
- 支援 `argument-hint` 提示文字同自動安全清晰模式（Auto-Clarity）。
