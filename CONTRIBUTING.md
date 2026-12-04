# Contributing

Thank you for looking. The kit is small on purpose; these are the few things a change needs.

## Reporting something

[Open an issue](https://github.com/tudotype/tudopress/issues) and say: what you ran or asked your agent, what you expected, what happened, and your Studio, WordPress and PHP versions (`studio --version`, `studio wp core version`). Never paste a site's admin password, and leave out the owner's name if the site isn't yours.

A rule in the playbook that is wrong for your kind of site is a welcome issue too. Say what kind of site, and what the rule cost you.

## Changing something

1. **Read [`PLAYBOOK.md`](PLAYBOOK.md) first.** The theme and the plugin put its rules into code; a change that breaks a rule needs the rule changed too, with the reason.
2. **Theme** (`theme/tudopress/`): `bin/check-theme.py theme/tudopress` prints `CHECK_OK`. Then make a throwaway site with `bin/new-site.sh` and run `bin/validate-blocks.py <site folder>` (`VALID_OK`) and `bin/check-pages.py <its address>` (`PAGES_OK`). Delete the site afterwards: `studio delete --path <site folder>`.
3. **Plugin** (`plugin/tudopress-helper/`): `php -l` on every file, then load wp-admin as a builder and as someone who isn't one.
4. **Skills** (`skills/`): bump the version in `.claude-plugin/plugin.json`. Say in the pull request whether you ran the skill on a real site, a throwaway one, or not at all.
5. **Docs with facts that age** (prices, plan limits, versions): put the date you checked next to the fact.
6. Add a line to [`CHANGELOG.md`](CHANGELOG.md).

CI runs the file checks on every push. It can't run the ones that need a site: say in the pull request what you ran.

## House rules

- **No build step.** Plain PHP, CSS, JavaScript with `wp.*` globals, Bash, and Python's standard library. Everything must work as a zip upload and a fresh clone.
- **Presets, never literal values**, in templates, patterns and pages. No HTML comments inside block markup. Every group block has a name.
- **Tools measure; they don't judge taste.** A check fails on what is broken (a dead link, an invalid block) and notes what might be fine.
- **Only widely published knowledge**, with its source. No one's private design method, no client's name, nothing learnt under confidence.
- **Honest about testing.** The README's "Tested" section says what was run, when, and what wasn't. Keep it true.
- Words: plain English, British spelling, the owner's point of view.

## Licence

By contributing you agree your work is released under GPL-2.0-or-later, like the rest.
