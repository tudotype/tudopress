# TudoPress

A kit for building a small WordPress site with an AI agent and [WordPress Studio](https://developer.wordpress.com/studio/), and putting it on WordPress.com. Your own site, or one you build for someone else.

It covers the parts that come before and after the design: a site that starts with sane settings, checks that say whether the editor and the visitor get what you meant, a dashboard the person running the site can use, the launch, and the hand-over.

## Who it's for

- **You want a site of your own** (a blog, a portfolio, a small business) and you'd rather tell an agent what you want than learn theme development.
- **You build sites for other people** (a friend's café, a client's studio) and want them to own and run the result without calling you.
- **You already have a WordPress site** and want to redesign it without losing what's on it.

It is not a page builder and not a design tool. It doesn't choose a design for you: bring one (a Figma file, a `DESIGN.md`, a site you like, your own taste), or use one of the tools in [`docs/sources.md`](docs/sources.md) to get one, and the kit takes it from there.

## What you get

After one command or one sentence to your agent, a local site with:

- a plain block theme named after your site, where every colour, font and spacing lives in `theme.json` and stays editable in the Site Editor;
- Home, About and Contact pages built from sections you can rearrange, and a private Site guide page;
- comments off, login names private, search engines kept away until launch;
- a dashboard that opens on the handful of things you actually do, and a checklist that speaks up before you publish an image with no description.

Then three checks you can run at any time, each ending in one word: `CHECK_OK` (the theme's files), `VALID_OK` (every block opens in the editor), `PAGES_OK` (every page a visitor gets answers and has its basics).

## Quick start

You need [WordPress Studio](https://developer.wordpress.com/studio/) with its command line switched on (Studio → Settings → General → Studio CLI for terminal).

**With Claude Code**, install the kit once. The skills bring the theme, the plugin and the scripts with them:

```bash
claude plugin marketplace add tudotype/tudopress
```

```bash
claude plugin install tudopress@tudopress
```

Then say what you want, or call a skill by name:

| Say | Skill |
|---|---|
| "Start a site for my pottery studio" | `/tudopress:new-site` |
| "Redesign my blog without losing anything" | `/tudopress:redesign` |
| "Build the site from this Figma file" | `/tudopress:figma-to-site` |
| "Make a site for a holiday rental" | `/tudopress:rental-site` |
| "Is the dashboard easy enough for someone who isn't technical?" | `/tudopress:backoffice-audit` |
| "Put it online" | `/tudopress:launch` |
| "Hand it over to its owner" | `/tudopress:handoff` |

**Without Claude Code**, clone the repository anywhere and run the scripts:

```bash
git clone https://github.com/tudotype/tudopress.git
```

```bash
tudopress/bin/new-site.sh maria-ceramics "Maria Ceramics" --lang pt_PT --tz Europe/Lisbon
```

**With another agent** (Codex, Cursor, Studio's own `studio code`): the skills are plain Markdown. Point the agent at `skills/<name>/SKILL.md` in your clone and set `TUDOPRESS_KIT` to the clone's path. This hasn't been tried; say how it went in an issue.

Working on the kit itself: `claude plugin marketplace add <path to your clone>` installs it from the clone.

## How a site goes

1. **Brief.** One sentence: who the site is for and the one thing a visitor should do. Pages, words, photos.
2. **Make the site** locally. Nothing is online and nothing costs money yet.
3. **Design** in `theme.json`: palette, type, spacing.
4. **Pages** from sections. The words and pictures live in the pages, never in code.
5. **Check**: the three checks above, four screen widths, a phone.
6. **Launch** on WordPress.com: the owner's account, the plan, the domain, email kept working.
7. **Hand over**, when the owner isn't you: their login, a simpler menu, a 30-minute session where they drive.

[`PLAYBOOK.md`](PLAYBOOK.md) has the rules behind each step and why each exists. Most come from mistakes made on a real site.

## What's in it

| Path | What |
|---|---|
| [`PLAYBOOK.md`](PLAYBOOK.md) | **Start here.** The workflow and the rules that apply to almost every small site, and why |
| [`docs/backoffice-for-humans.md`](docs/backoffice-for-humans.md) | Making wp-admin easy for non-technical owners: principles and a checklist |
| [`docs/hosting-and-costs.md`](docs/hosting-and-costs.md) | WordPress.com plans, domains, email, what to tell the owner |
| [`docs/site-guide-template.md`](docs/site-guide-template.md) | The private "how this site works" page each site gets |
| [`docs/design-basics.md`](docs/design-basics.md) | Basic, widely published design rules (type, contrast, structure, phone) and their sources |
| [`docs/rental-themes.md`](docs/rental-themes.md) | WordPress.com themes for a holiday rental, plans and what they include, how to re-run the search |
| [`docs/sources.md`](docs/sources.md) | Other people's tools the kit borrows from or points to (Team51's plugins, Ipsum): what it took, caveats |
| `theme/tudopress/` | A plain block theme to copy and rename per site: everything in `theme.json`, two colour variations, a typography variation, a "Card" block style, 7 section patterns and 3 page layouts |
| `plugin/tudopress-helper/` | The dashboard plugin, the same on every site (below) |
| `bin/new-site.sh` | One command: a Studio site with the theme renamed, the plugin, sane settings and starter pages |
| `bin/add-kit.sh` | Copies the renamed theme and the plugin into a site that already exists; activates nothing |
| `bin/check-theme.py` | Checks a block theme's files for what breaks or confuses the editor |
| `bin/validate-blocks.py` | Loads every template, part, pattern, page and post of a Studio site in its real editor (through Studio's validator) and says which blocks are invalid; changes nothing |
| `bin/check-pages.py` | Reads the pages a visitor gets: every address answers, no broken internal links, title, language, main landmark, alt text; notes headings, vague links, leftover drafts. Takes a list of addresses, to prove a redesign kept them |
| `bin/package.sh` | Zips a site's theme and the plugin for upload to WordPress.com |
| `bin/token-tracker.py` | What a build costs: `start` / `mark "phase"` / `report` sum the tokens of a Claude Code session (and its sub-agents) per phase and model from its own transcripts; prices are passed in, never built in |
| `bin/contrast.py` | The WCAG contrast of every palette colour on every other, from a theme.json |
| `bin/measure-page.js` | Paste into a browser console: typefaces, font files, sizes, colours, contrast failures, headings, empty paragraphs, tap targets… of the rendered page |
| `skills/` | Claude Code skills: `new-site`, `redesign`, `figma-to-site`, `rental-site`, `launch`, `handoff`, `backoffice-audit`. The repository is itself the Claude Code plugin, so the skills find the theme, the helper plugin and the scripts wherever it is installed |

## TudoPress Helper

A plugin for the dashboard, the same on every site. Settings → TudoPress; each part is a checkbox. A **builder** is someone ticked in those settings (the person who set the site up) and always sees the full WordPress menu; on your own site that is you, and the simple menu only matters if other people will edit.

- **Start here** panel first on the dashboard: "Edit the home page", "Write a news post", "Change the menu", "Colours and fonts"…, plus the site guide and, on a site built for someone else, "Ask <the builder>".
- **Simple menu** for everyone except builders (Tools, Plugins, code editors, Comments hidden), with a profile switch that brings it all back.
- **Shorter block list** and only the site's own patterns; no Openverse; no code editor for owners.
- **Before you publish**: alt text, heading jumps, "click here" links and bare web addresses, empty paragraphs used as spacing, missing featured image or excerpt, each with "Show me". Advises, never blocks.
- **Ready to launch?** for builders, the same checks in Tools → Site Health: name, tagline, icon, home page, menu, samples gone, privacy policy, time zone, permalinks, site guide, search engines.
- **Quiet defaults**: comments off, login names private (author/date archives, user list), YouTube privacy mode.
- **Help tips for your own fields**: `hwh_help_tip()` and `hwh_field()`.
- The site's icon and name on the login screen.

Filters: `hwh_start_tasks`, `hwh_hidden_blocks`, `hwh_launch_checks`.

## Requirements

WordPress Studio with its CLI, WordPress 6.8+ (tested on 7.1.5), PHP 8.0+, Python 3 and Perl (both ship with macOS). Built and tested on macOS; the scripts are plain Bash and Python and should run on Linux, which nobody has tried.

## Tested

**2026-12-03**, Studio CLI 1.20.0-dev6, WordPress 7.1.5, PHP 8.4, on a throwaway site made by `bin/new-site.sh` with `--lang pt_PT`: the script runs to the end (it had stopped at `studio create`: the CLI no longer takes `--wp auto-update`; the default is now `latest`); `bin/validate-blocks.py` finds all 7 templates, 2 parts, 10 patterns and the pages valid; `bin/check-pages.py` reads the home, About and Contact pages with no failure; a single post, a 404 and a search answer without a PHP error; the dashboard, Settings → TudoPress, Site Health and the new-post screen load as the builder without a PHP error. Both checks were also run against a page broken on purpose (an HTML comment in a group, a Custom HTML image with no alt, a dead link) and failed on it. `bin/add-kit.sh` was run against a scratch folder only.

**2026-10-31**, WordPress 7.1.4, in the browser: page layouts appear in "Choose a pattern" with no core patterns; nested section patterns expand on insert; the simple menu, hidden blocks, Openverse and code-editor switches, the pre-publish checklist, the settings screen, the author-archive redirect and the hidden user list all behave as described.

**Not yet tested:** Studio Sync push to a Personal plan; the plugin on WordPress.com; the `redesign` skill on a real site (written 2026-12-03 from the Studio CLI's own help); wp-admin as a non-builder since October.

## What it doesn't do

- **Choose or draw a design.** See [`docs/sources.md`](docs/sources.md) for tools that do.
- **Match a mock pixel for pixel.** The starter theme is restyled, not generated from a design; for that, Team51's `html-to-block-theme`.
- **Check layout, contrast or scripts on the rendered page** by itself: `bin/check-pages.py` reads HTML only. `bin/measure-page.js` covers more, in a browser.
- **Host anything.** The launch skill is written for WordPress.com; the theme and the plugin work on any WordPress 6.8+.

## Where it comes from

One real site, [tudotype.com](https://tudotype.com), and what building it taught about dashboards people can use; conventions from Automattic Special Projects' `html-to-block-theme` plugin and from Ipsum, the theme proposed as WordPress's next default. The repository holds widely published knowledge and tools that measure. It deliberately holds no one's design method: the skills call a `design-review` skill if you have one of your own, and work without it.

## Contributing

Found something that breaks, or a rule that's wrong for your kind of site? [Open an issue](https://github.com/tudotype/tudopress/issues). [`CONTRIBUTING.md`](CONTRIBUTING.md) says what a change needs before it's merged. [`CHANGELOG.md`](CHANGELOG.md) says what changed.

## Licence

GPL-2.0-or-later, like WordPress. See [`LICENSE`](LICENSE).
