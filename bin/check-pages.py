#!/usr/bin/env python3
"""Checks the pages a visitor gets, as HTML: what bin/check-theme.py can't see in the files.

    bin/check-pages.py <site address> [--urls <file>] [--max 50]

Without --urls it starts at the home page and follows the site's own links (the sitemap is
off while search engines are discouraged), so a page nothing links to isn't read. With
--urls it fetches exactly the addresses in the file and follows nothing, one per line: full addresses or paths. After a redesign, pass the list saved
before it, so every old address is proved to still answer.

FAIL (exit 1): a page or an internal link that doesn't answer, a PHP error printed on the
page, no <title>, no lang, no viewport, no main landmark, an image with no alt attribute.
NOTE (exit 0): things to look at, which can be right: number of h1, skipped heading levels,
links whose text says nothing, no meta description, "DRAFT" left in the text, images
without width and height.

It reads HTML only: no JavaScript, no layout, no contrast. For those, bin/measure-page.js in
a browser. Needs Python 3; nothing else. Ends with PAGES_OK when nothing failed.
"""
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

VAGUE = {
    "click here", "here", "read more", "more", "link", "this",
    "clique aqui", "aqui", "ler mais", "saber mais", "mais",
}
PHP_ERROR = re.compile(r"<b>(Fatal error|Warning|Notice|Deprecated|Parse error)</b>:")
SKIP_LINK = re.compile(r"/(wp-admin|wp-login\.php|wp-json|feed|xmlrpc\.php)|\?(replytocom|share)=|\.(jpe?g|png|gif|webp|avif|svg|pdf|zip|mp4|webm|mov|css|js|ico|xml)$", re.I)


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self.viewport = False
        self.description = False
        self.has_main = False
        self.headings = []      # (level, text)
        self.images_no_alt = []
        self.images_no_size = 0
        self.images = 0
        self.links = []         # (href, text, has_label)
        self.text = []
        self._in = []           # open elements we collect text for
        self._buffer = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "meta":
            name = (a.get("name") or "").lower()
            if name == "viewport":
                self.viewport = True
            if name == "description" and (a.get("content") or "").strip():
                self.description = True
        elif tag == "main" or a.get("role") == "main":
            self.has_main = True
        elif tag == "img":
            self.images += 1
            if "alt" not in a:
                self.images_no_alt.append(a.get("src", "")[-60:])
            if not (a.get("width") and a.get("height")):
                self.images_no_size += 1
            if "a" in self._buffer and a.get("alt"):
                self._buffer["a"]["text"] += a["alt"]
        if tag in ("title", "h1", "h2", "h3", "h4", "h5", "h6", "a"):
            self._buffer[tag] = {"text": "", "attrs": a}

    def handle_endtag(self, tag):
        if tag not in self._buffer:
            return
        entry = self._buffer.pop(tag)
        text = " ".join(entry["text"].split())
        if tag == "title":
            self.title = text
        elif tag == "a":
            href = entry["attrs"].get("href")
            if href:
                label = entry["attrs"].get("aria-label") or entry["attrs"].get("title")
                self.links.append((href, text, bool(label)))
        else:
            self.headings.append((int(tag[1]), text))

    def handle_data(self, data):
        for entry in self._buffer.values():
            entry["text"] += data
        self.text.append(data)


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "tudopress-check-pages"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            body = response.read()
            kind = response.headers.get("Content-Type", "")
            return response.status, response.geturl(), kind, body
    except urllib.error.HTTPError as error:
        return error.code, url, error.headers.get("Content-Type", ""), error.read()
    except (urllib.error.URLError, OSError) as error:
        return 0, url, "", str(error).encode()


def same_site(url, base):
    return urllib.parse.urlsplit(url).netloc == urllib.parse.urlsplit(base).netloc


def clean(url):
    url = urllib.parse.urldefrag(url)[0]
    parts = urllib.parse.urlsplit(url)
    return url + "/" if not parts.path and not parts.query else url


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        sys.exit(__doc__)
    base = args[0] if "://" in args[0] else "http://" + args[0]
    base = base.rstrip("/") + "/"
    limit = int(args[args.index("--max") + 1]) if "--max" in args else 50
    listed = None
    if "--urls" in args:
        with open(args[args.index("--urls") + 1], encoding="utf-8") as handle:
            listed = [urllib.parse.urljoin(base, line.strip()) for line in handle if line.strip()]
        # A list saved from the live site is checked on this one: keep the path, swap the host.
        listed = [urllib.parse.urljoin(base, urllib.parse.urlsplit(u).path.lstrip("/") +
                  ("?" + urllib.parse.urlsplit(u).query if urllib.parse.urlsplit(u).query else ""))
                  for u in listed]

    queue = list(listed) if listed else [base]
    seen, fails, notes, link_sources = set(), [], [], {}
    pages = no_description = 0

    while queue and pages < limit:
        url = clean(queue.pop(0))
        if url in seen:
            continue
        seen.add(url)
        status, final, kind, body = fetch(url)
        path = url[len(base) - 1:] if url.startswith(base) else url
        if status == 0 or status >= 400:
            source = link_sources.get(url)
            fails.append("%s answers %s%s" % (path, status or "nothing", " (linked from %s)" % source if source else ""))
            continue
        if "html" not in kind:
            continue
        pages += 1
        html = body.decode("utf-8", "replace")
        page = Page()
        page.feed(html)

        if PHP_ERROR.search(html):
            fails.append("%s prints a PHP error" % path)
        if not page.title:
            fails.append("%s has no <title>" % path)
        if not page.lang:
            fails.append("%s has no lang on <html>" % path)
        if not page.viewport:
            fails.append("%s has no viewport meta: phones will show it zoomed out" % path)
        if not page.has_main:
            fails.append("%s has no main landmark" % path)
        for src in page.images_no_alt:
            fails.append("%s has an image with no alt attribute: …%s" % (path, src))

        h1 = [text for level, text in page.headings if level == 1]
        if len(h1) != 1:
            notes.append("%s has %d h1 (%s)" % (path, len(h1), "; ".join(h1)[:80] or "none"))
        previous = 0
        for level, text in page.headings:
            if previous and level > previous + 1:
                notes.append("%s jumps from h%d to h%d at \"%s\"" % (path, previous, level, text[:50]))
            previous = level
        if not page.description:
            no_description += 1
        if page.images_no_size:
            notes.append("%s has %d of %d images without width and height (the page shifts as they load)" % (path, page.images_no_size, page.images))
        if re.search(r"\bDRAFT\b", " ".join(page.text)):
            notes.append("%s still says DRAFT" % path)

        for href, text, labelled in page.links:
            if href.startswith(("#", "mailto:", "tel:", "javascript:")):
                continue
            target = clean(urllib.parse.urljoin(final, href))
            if not text and not labelled:
                notes.append("%s has a link with no text → %s" % (path, href[:60]))
            elif text.lower().strip(" .…→»") in VAGUE:
                notes.append("%s has a link that only says \"%s\"" % (path, text))
            elif re.match(r"https?://", text):
                notes.append("%s shows a bare address as link text: %s" % (path, text[:60]))
            if listed is None and same_site(target, base) and not SKIP_LINK.search(target) and target not in seen:
                link_sources.setdefault(target, path)
                queue.append(target)

    left = len([u for u in queue if clean(u) not in seen])
    print("%d pages read from %s%s" % (pages, base, " (%d addresses not reached: raise --max)" % left if left else ""))
    if no_description:
        notes.append("%d of %d pages have no meta description (WordPress adds none by itself; Jetpack does on WordPress.com)" % (no_description, pages))
    for note in sorted(set(notes)):
        print("NOTE  " + note)
    for fail in sorted(set(fails)):
        print("FAIL  " + fail)
    print("\n%d failures, %d notes" % (len(set(fails)), len(set(notes))))
    if fails:
        sys.exit(1)
    print("PAGES_OK")


if __name__ == "__main__":
    main()
