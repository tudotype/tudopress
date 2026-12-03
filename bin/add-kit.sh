#!/usr/bin/env bash
# Adds the kit to a WordPress site that already exists: the starter theme (renamed) and
# the TudoPress Helper plugin are copied into its wp-content. Nothing is activated and no
# setting, page or existing file is changed: that stays a decision made on the site.
#
#   bin/add-kit.sh <site folder> <theme-slug> "<Site name>" [--no-plugin]
#
# It refuses a theme slug that already exists in the site. An existing copy of the helper
# plugin is left as it is.
set -euo pipefail

KIT="$(cd "$(dirname "$0")/.." && pwd)"
USAGE='usage: add-kit.sh <site folder> <theme-slug> "<Site name>" [--no-plugin]'
SITE="${1:?$USAGE}"
SLUG="${2:?$USAGE}"
NAME="${3:?$USAGE}"
WITH_PLUGIN=1
[ "${4:-}" = "--no-plugin" ] && WITH_PLUGIN=0

[[ "$SLUG" =~ ^[a-z0-9-]+$ ]] || { echo "The slug takes lowercase letters, digits and hyphens: $SLUG" >&2; exit 1; }
[ -d "$SITE/wp-content/themes" ] || { echo "$SITE doesn't look like a WordPress site (no wp-content/themes)." >&2; exit 1; }
THEME="$SITE/wp-content/themes/$SLUG"
[ -e "$THEME" ] && { echo "$THEME already exists. Pick another theme slug." >&2; exit 1; }

PREFIX="${SLUG//-/_}"

echo "→ Theme: starter theme renamed to $SLUG (not activated)"
cp -R "$KIT/theme/tudopress" "$THEME"
# The same single pass as new-site.sh: text domain, function prefix, pattern slugs, name.
find "$THEME" -type f \( -name '*.php' -o -name '*.css' -o -name '*.json' -o -name '*.html' \) -print0 |
	HW_PREFIX="$PREFIX" HW_SLUG="$SLUG" HW_NAME="$NAME" xargs -0 perl -pi -e \
		's/(tudopress_|tudopress|TudoPress)/$1 eq "tudopress_" ? "$ENV{HW_PREFIX}_" : $1 eq "tudopress" ? $ENV{HW_SLUG} : $ENV{HW_NAME}/ge'

if [ "$WITH_PLUGIN" = 1 ]; then
	PLUGIN="$SITE/wp-content/plugins/tudopress-helper"
	if [ -e "$PLUGIN" ]; then
		echo "→ Plugin: TudoPress Helper is already there, left as it is"
	else
		echo "→ Plugin: TudoPress Helper (not activated)"
		mkdir -p "$SITE/wp-content/plugins"
		cp -R "$KIT/plugin/tudopress-helper" "$PLUGIN"
	fi
fi

if [ ! -e "$SITE/.deployignore" ]; then
	# Keeps notes and work files out of preview sites and Studio Sync pushes.
	printf '%s\n' '*.md' '*.log' 'before/' 'after/' 'wp-content/upgrade/' > "$SITE/.deployignore"
	echo "→ Wrote $SITE/.deployignore"
fi

echo
echo "✓ The kit is in $SITE"
echo "  Next, from that folder: studio wp theme activate $SLUG (locally only),"
echo "  and studio wp plugin activate tudopress-helper if the owner wants it."
