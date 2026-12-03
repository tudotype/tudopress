---
name: redesign
description: Redesigns a WordPress site that already exists and has content (a colleague's blog, a friend's old site), working on a local WordPress Studio copy and putting the new design live without losing posts, addresses, subscribers or anything the owner changed meanwhile. Use when the user wants to "redesign <someone>'s site", "give my blog a new look", "refresh an existing WordPress site", "pull the site into Studio and restyle it", or has a design (HTML directions, a DESIGN.md, Figma) to apply to a site that is already online. For a site that doesn't exist yet use `new-site`.
---

# Redesign

A new site starts empty; a redesign starts with years of someone's content and a live site people visit. The work is local and reversible until the last step, and the last step is the risky one: **the live site is the source of truth**, and a careless push replaces it.

KIT = `$TUDOPRESS_KIT` when it is set, otherwise the folder this plugin was installed in (two levels above this file: the one that holds `PLAYBOOK.md`). Read `KIT/PLAYBOOK.md` §3, §7 and §8 first.

## 1. Brief

Ask only what you can't find. One message:

1. Which site (address), and where is it hosted? (WordPress.com and which plan, another host, not WordPress at all)
2. Who owns it, and does the user have an Administrator account on it?
3. What must stay exactly as it is? (addresses of posts and pages, the newsletter, forms, comments, a shop, a language)
4. What do they want changed, and what do they dislike today? Sites they like?
5. Is there a design already (HTML directions, a `DESIGN.md`, Figma), or is choosing one part of the job?
6. Will the owner keep writing on the live site while this goes on?

## 2. Before

Nothing is changed in this step.

- Ask the user to save the home page and two or three typical pages to the Wayback Machine (web.archive.org → Save Page Now). It is their site's public record; don't submit addresses for them without their go.
- Screenshots of the same pages at 1440 and 375 wide (Studio's `take_screenshot`, or the browser pane), kept in `~/Studio/<slug>/before/`. Step 8 takes the same shots again.
- The list of public addresses, one per line, in `~/Studio/<slug>/before/urls.txt`: from the sitemap (`/sitemap.xml`, `/wp-sitemap.xml`) or `studio wp post list --post_type=post,page --post_status=publish --field=url` once the site is local. Step 9 checks every one.

## 3. Bring it local

Into a **new** Studio site; never over an existing one.

- **WordPress.com:** `studio auth login` (the user does it), `studio create --path ~/Studio/<slug> --name "<Name>" --skip-browser`, then from that folder `studio pull --remote-site <address>`. Read `studio pull --help` for the options; pull everything the first time.
- **WordPress elsewhere:** a full backup from the host, then `studio import <file>` (`.zip`, `.tar.gz`, `.sql`, `.wpress` and WordPress exports are accepted).
- **Not WordPress:** `studio create --from <address>` captures the pages. From here the job is closer to `new-site` with imported content; say so.

Write down in `~/Studio/<slug>/BRIEF.md` (outside `wp-content`, and `.deployignore` keeps `*.md` out of pushes; create that file as `new-site.sh` does if it is missing):

```bash
studio wp theme list --status=active --fields=name,version
studio wp plugin list --status=active --fields=name,version
studio wp post list --post_type=wp_template,wp_template_part,wp_global_styles --fields=ID,post_name,post_type
studio wp post list --post_type=post,page --post_status=publish --format=count
```

The third line shows what the owner changed in the Site Editor. Those copies live in the database and win over theme files; a new theme doesn't inherit them, so anything worth keeping there (a footer text, a menu) has to be carried over by hand.

## 4. Know the content before designing

A redesign that ignores the content designs for a site that doesn't exist. Read the site, then add to `BRIEF.md`:

- How many posts and pages, over how many years, how often lately. The longest post, the shortest, one with many images, one with code or tables, one with no featured image: these five are the test pages for every design decision.
- What the posts are about (categories, tags, the subjects that keep coming back) and which pages visitors land on, if the owner has stats.
- What the site does besides showing pages: newsletter, forms, comments, embeds, a portfolio or other post type, more than one language.

Then ask the owner two or three questions the content raised (what they want to be found for, what they're proud of, what can go). Their answers, in their words, go in the brief.

## 5. Choose the route

Say which route you suggest and why; the user decides.

- **A. Keep the theme, change its styles.** When the structure works and the look doesn't. Colours, type and spacing in Global Styles or the theme's `theme.json`; no new theme. The smallest change and the safest launch.
- **B. The kit's theme.** When the current theme is old (not a block theme), heavy, or abandoned. `KIT/bin/add-kit.sh ~/Studio/<slug> <theme-slug> "<Name>"` copies the starter theme renamed and the helper plugin into the existing site, and activates neither. Then `new-site` §3 (design in `theme.json`) and §4 (pages).
- **C. A designed direction.** When choosing the design is part of the job. Team51's `sp-site-design-harness` gives HTML directions from the brief and, once the owner picks one, a `DESIGN.md`; their `html-to-block-theme` builds a theme from it (`KIT/docs/sources.md` has the caveats: slow, pinned to one model). Or apply the `DESIGN.md` to the kit's theme by hand, as `new-site` §3 describes. Check the result against `KIT/PLAYBOOK.md` §3 either way.

Whichever route: **build beside the old theme, never inside it**, and activate the new one locally only. The old theme stays installed, here and on the live site: it is the way back.

Keep `~/Studio/<slug>/CHANGES.md` from the first edit: every change that lives in the **database** and not in a theme file (the home page's blocks, a menu, a setting, a page's template, a plugin switched on or off). Step 9 needs that list.

## 6. Keep what works

- **Addresses.** Same permalink structure, same slugs. If one must change, a redirect (WordPress.com has no `.htaccess`: PHP or the Redirection plugin).
- **Every kind of page gets a look**, not just the home page: a single post (with the five test posts), the posts list, a category, search results, 404, a plain page. Blogs live in `single.html` and `archive.html`.
- **Old content in a new theme:** classic-editor posts, shortcodes, galleries, widgets (block themes have no widget areas: move what matters into the footer or a pattern), featured images at their old sizes.
- **Menus:** a classic menu doesn't become a Navigation block's menu by itself. Rebuild it and note it in `CHANGES.md`.
- **Subscribers, form entries, stats, comments** made on the live site after the pull exist only there. See step 9.

## 7. The owner's dashboard

Ask before installing TudoPress Helper on someone else's site: a non-technical owner gains from the Start here panel and the simple menu; a colleague who lives in wp-admin may only want the pre-publish checklist, or nothing. Each part is a checkbox in Settings → TudoPress. `/tudopress:backoffice-audit` works with or without it.

## 8. Check

1. `KIT/bin/check-theme.py <theme folder>` → `CHECK_OK` (routes B and C).
2. `KIT/bin/validate-blocks.py ~/Studio/<slug>` → `VALID_OK`: old posts and pages are checked too, which is where a redesign finds its surprises. A failure in a years-old post is reported to the owner, not rewritten.
3. `KIT/bin/check-pages.py <local address> --urls ~/Studio/<slug>/before/urls.txt` → `PAGES_OK`: every address the old site had still answers. Then once without `--urls`, for broken links and the notes.
4. The same screenshots as step 2, into `~/Studio/<slug>/after/`. Look at each pair. Then the five test posts and every kind of page from step 6, at 1440, 1024, 768 and 375.
5. If Studio's MCP server is registered: `need_for_speed` and `rank_me_up` on the home page and one post, before and after if you can. If Team51's Kosh is installed, run it on the preview link.
6. Show the owner a Studio preview (`studio preview create`; public to anyone with the link, 7 days) only with the user's go.

## 9. Go live

**Every action in this step needs the user's explicit go for that action.** Read `studio push --help` first and don't guess what an option carries.

Choose with the user:

- **Theme as files, content replayed (preferred).** The theme goes up alone: `studio push --options themes --remote-site <address>`, or `KIT/bin/package.sh` and Appearance → Themes → Add Theme → Upload. Then, on the live site, activate it and replay `CHANGES.md` item by item (by hand, or with the WordPress.com MCP tools if they are available). Nothing the owner wrote meanwhile is touched.
- **Everything at once.** Only if the owner agreed not to touch the site, you pulled again just before, redid the work on that fresh copy, and nothing has arrived on the live site since. A full push replaces the remote database: posts, comments and settings changed there after your pull are gone. Jetpack's subscribers and form entries are kept on WordPress.com's side, but check for this site rather than assume.

Before either: a backup of the live site as it is (`studio pull` into a second, untouched Studio site, or the host's own backup), and the old theme left installed.

After: Settings → Permalinks → Save; `KIT/bin/check-pages.py <live address> --urls ~/Studio/<slug>/before/urls.txt` and list any address that doesn't answer; look at the home page, one post and the menu on a phone. If something is wrong, Appearance → Themes → activate the old theme, then fix locally.

## 10. Report

The live address, the before and after pairs, what changed and what was kept on purpose, addresses that redirect, anything still to do by the owner, and how to go back (the old theme's name; where the backup is).

## Rules

- Never push a database over a live site the owner is using. Never push anything without the user's go for that push.
- Never edit, deactivate or delete the old theme; never work in the Studio site that holds the backup.
- Never delete the owner's content to make a design fit. A design that needs shorter titles or fewer posts is the wrong design.
- Nothing private on a preview.
