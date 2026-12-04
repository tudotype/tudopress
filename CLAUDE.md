# CLAUDE.md — TudoPress kit

A kit for building small WordPress sites with WordPress Studio and an AI agent, your own or one for someone else. `README.md` says what's here; `PLAYBOOK.md` holds the rules and their reasons. Read the playbook before changing the theme or the plugin.

## Working here

- **This repository is the template.** Sites made from it live in `~/Studio/<slug>/` with their own renamed copy of the theme. A fix that applies to every site goes here; a change for one owner goes in their site.
- **The theme is renamed per site** by `bin/new-site.sh` (one pass: `tudopress_` → prefix, `tudopress` → slug, `TudoPress` → site name). Keep the theme's own text free of those words except as identifiers, or a rename garbles it.
- **The helper plugin isn't renamed**: it's one plugin on every site, updated by copying the new version over.
- After any change to `theme/`: `bin/check-theme.py theme/tudopress` must print `CHECK_OK`, and on a throwaway Studio site made with `bin/new-site.sh`, `bin/validate-blocks.py <site>` must print `VALID_OK` and `bin/check-pages.py <address>` must print `PAGES_OK`. Test on a throwaway Studio site, never on a real one.
- After any change to `plugin/`: `php -l` on every file (`~/.studio/php-bin/*/php -l`), then load wp-admin as a builder and as a non-builder.
- Block markup follows Gutenberg's serialization exactly (one delimiter per line, a blank line between siblings, the wrapper element on the opening line of its first child). No HTML comments inside block markup. Every group has `metadata.name`.
- PHP follows the WordPress coding standards, tabs, everything escaped at output. Plain JS with `wp.*` globals: no build step, ever.
- Skills in `skills/`. Bump `.claude-plugin/plugin.json` version on every skill change, then `claude plugin update tudopress@tudopress`.
- Commit only when asked.

## Public-safe by rule

This repository is public. It holds only **basic, widely published knowledge** (WCAG, Butterick's public rules, WordPress and Team51/Ipsum conventions) and **neutral tools** (they measure; they don't judge). The maintainer's own design method is not part of it and lives in a private plugin; the skills here call a `design-review` skill when the user has one and work without it.

Never write here: anything from that private skill (don't summarise it here either), anyone's design judgement on a particular project, any client's name, findings or review. When something learnt on a project is generic and published elsewhere, add it to `docs/design-basics.md` with its public source; when it's one person's judgement, it doesn't belong here. Unsure: ask.

Git history keeps everything ever committed: check a change against this list *before* committing, not before publishing.
