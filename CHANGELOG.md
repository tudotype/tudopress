# Changelog

The version is the Claude Code plugin's, in `.claude-plugin/plugin.json`. Dates are when the change was made.

## 0.7.0 (2026-12-04)

- The kit is now written for anyone building a small site, their own or someone else's. "The owner" is whoever runs the site; the hand-off and account steps say what to skip when that is you.
- `bin/new-site.sh` no longer assumes a time zone: without `--tz` the site keeps WordPress's own.
- No personal paths or private tools in the skills. A `design-review` skill is used when you have one of your own.
- README rewritten for a first-time reader. New: `CONTRIBUTING.md`, issue templates, this file.

## 0.6.0 (2026-12-03)

- Fixed: `bin/new-site.sh` stopped at `studio create` on current Studio CLIs (`--wp auto-update` is no longer accepted). The default is `latest`.
- New: `bin/validate-blocks.py`, every template, part, pattern, page and post opened in the site's real editor through Studio's validator, read-only.
- New: `bin/check-pages.py`, the pages a visitor gets: answers, links, title, language, landmark, alt text.
- First recorded end-to-end run on a throwaway site (see README, "Tested").

## 0.5.0 (2026-12-03)

- The repository is itself the Claude Code plugin: skills moved to `skills/` and find the kit wherever it is installed. Install with `claude plugin marketplace add tudotype/tudopress`.
- New skill: `redesign`, for a site that exists and keeps its content.
- New: `bin/add-kit.sh`, the theme and plugin copied into an existing site, nothing activated.
- `new-site` takes a `DESIGN.md` as the brief for `theme.json`.
- CI: theme check, PHP, Python, shell and JSON parsing.

## 0.4.0 (2026-10-31)

- First public commit: starter theme, TudoPress Helper plugin, playbook, and the skills `new-site`, `figma-to-site`, `rental-site`, `launch`, `handoff`, `backoffice-audit`.
