# Changelog

## 0.5.0 — 2026-12-29

- Install czero, czero-pr and czero-mcp together from source.
- Render Markdown with `czero compare before.log after.log --format markdown`.
- Recognize common Rust, npm, Go test, pytest and Python lint output. Use explicit levels in JSON Lines logs. Recognized diagnostics can change CI counts, so regenerate baselines when upgrading.
- Add format, privacy and exit-code tests. The editor guide includes installed and source-based setup.

## 0.1.0
- Portable single-file CLI, built-in demo and diagnostic log search.
- Marked, bounded log packing and noninteractive command wrapper.
- Lexical Git file excerpt selection.
- SQLite project notes, checkpoints, and local character-based metrics.
- Opt-in Claude Code checkpoint hooks.
- Test suite, source distribution configuration, release workflow and static product site.
