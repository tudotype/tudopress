#!/usr/bin/env python3
"""Checks that the editor accepts every block of a Studio site's theme and content.

    bin/validate-blocks.py <site folder> [--theme <slug>] [--no-content]

It hands each template, template part, pattern (as WordPress renders it) and each page and
post to the block validator of Studio's MCP server (`studio mcp`, tool `validate_blocks`),
which loads them in the site's real editor. Content is always passed inline, so nothing is
rewritten: the validator fixes a file in place when it is given a path, and this never does.

The site must be running. Ends with VALID_OK, or lists what failed and exits 1.
Needs the Studio CLI and Python 3; nothing else.
"""
import json
import os
import re
import subprocess
import sys

MARK = "@@TUDOPRESS_JSON@@"


def studio_wp_json(site, php):
    """Runs PHP in the site and returns what it printed between two markers, as JSON."""
    code = 'echo "%s" . wp_json_encode( %s ) . "%s";' % (MARK, php, MARK)
    out = subprocess.run(
        ["studio", "wp", "eval", code, "--path", site],
        capture_output=True, text=True,
    ).stdout
    found = re.search(re.escape(MARK) + "(.*?)" + re.escape(MARK), out, re.S)
    if not found:
        sys.exit("Couldn't read from the site. Is it running?  studio start --path " + site)
    return json.loads(found.group(1))


class Validator:
    def __init__(self, site):
        self.site = site
        self.proc = subprocess.Popen(
            ["studio", "mcp"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL, text=True,
        )
        self.next_id = 0
        self.call("initialize", {
            "protocolVersion": "2024-11-05", "capabilities": {},
            "clientInfo": {"name": "tudopress-validate-blocks", "version": "1"},
        })
        self.send({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def send(self, message):
        self.proc.stdin.write(json.dumps(message) + "\n")
        self.proc.stdin.flush()

    def call(self, method, params):
        self.next_id += 1
        self.send({"jsonrpc": "2.0", "id": self.next_id, "method": method, "params": params})
        while True:
            line = self.proc.stdout.readline()
            if not line:
                sys.exit("Studio's MCP server stopped answering.")
            try:
                reply = json.loads(line)
            except ValueError:
                continue
            if reply.get("id") == self.next_id:
                return reply

    def validate(self, content):
        reply = self.call("tools/call", {
            "name": "validate_blocks",
            "arguments": {"nameOrPath": self.site, "content": content},
        })
        result = reply.get("result", {})
        text = "\n".join(c.get("text", "") for c in result.get("content", []))
        if reply.get("error"):
            text = json.dumps(reply["error"])
        return bool(result.get("isError")) or bool(reply.get("error")), text

    def close(self):
        self.proc.kill()


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        sys.exit(__doc__)
    site = os.path.abspath(os.path.expanduser(args[0]))
    theme = args[args.index("--theme") + 1] if "--theme" in args else None
    with_content = "--no-content" not in args

    if not theme:
        theme = studio_wp_json(site, "get_stylesheet()")
    theme_dir = os.path.join(site, "wp-content", "themes", theme)
    if not os.path.isdir(theme_dir):
        sys.exit("No theme folder " + theme_dir)

    items = []  # (label, block markup)
    for folder in ("templates", "parts"):
        path = os.path.join(theme_dir, folder)
        for name in sorted(os.listdir(path)) if os.path.isdir(path) else []:
            if name.endswith(".html"):
                with open(os.path.join(path, name), encoding="utf-8") as handle:
                    items.append(("%s/%s" % (folder, name), handle.read()))

    patterns = studio_wp_json(site, (
        "array_values( array_map( function ( $p ) { return array( $p['name'], $p['content'] ); },"
        " array_filter( WP_Block_Patterns_Registry::get_instance()->get_all_registered(),"
        " function ( $p ) { return 0 === strpos( $p['name'], '%s/' ); } ) ) )" % theme
    ))
    items += [("pattern " + name, content) for name, content in patterns]

    if with_content:
        posts = studio_wp_json(site, (
            "array_map( function ( $p ) { return array( $p->post_type . ' \"' . $p->post_title . '\"',"
            " $p->post_content ); }, get_posts( array( 'post_type' => array( 'page', 'post',"
            " 'wp_template', 'wp_template_part', 'wp_block' ), 'post_status' => array( 'publish',"
            " 'private', 'draft' ), 'numberposts' => -1 ) ) )"
        ))
        items += [(label, content) for label, content in posts if content.strip()]

    validator = Validator(site)
    failed, noted = [], []
    for label, content in items:
        error, text = validator.validate(content)
        counts = re.search(r"(\d+)/(\d+) blocks valid", text)
        ok = not error and counts and counts.group(1) == counts.group(2)
        clean = "No editor serialization fixes needed" in text
        if ok and clean:
            print("ok    %s (%s blocks)" % (label, counts.group(2)))
        elif ok:
            print("note  %s: valid, but the editor would write it differently" % label)
            noted.append((label, text))
        else:
            print("FAIL  " + label)
            failed.append((label, text))
    validator.close()

    for label, text in noted + failed:
        print("\n--- %s\n%s" % (label, text.strip()))
    print("\n%d checked, %d failed, %d noted" % (len(items), len(failed), len(noted)))
    if failed:
        sys.exit(1)
    print("VALID_OK")


if __name__ == "__main__":
    main()
