#!/usr/bin/env bash
# Run from inside: Documents/Youmair/Skills research/
# Counts licenses across the v1 enriched set + flags anything that needs handling.

set -euo pipefail

V1="Skills/styles Skills/palettes Skills/typography Skills/rules Skills/workflows Skills/patterns Skills/commands Skills/charts Skills/components"

echo "================ SKILL KIT v1 LICENSE SWEEP ================"
echo

echo "--- Total files per v1 folder ---"
for d in $V1; do printf "%-22s %s\n" "$d" "$(find "$d" -name '*.md' 2>/dev/null | wc -l | tr -d ' ')"; done
echo

echo "--- License distribution across v1 (from frontmatter) ---"
grep -rhi "^license:" $V1 2>/dev/null | sed 's/[Ll]icense: *//' | tr '[:upper:]' '[:lower:]' | sort | uniq -c | sort -rn
echo

echo "--- CC-BY-SA files (ShareAlike = sticky, need segregation) ---"
grep -rli "^license:.*by-sa" $V1 2>/dev/null || echo "  (none found)"
echo

echo "--- Files sourced from whyashthakker (unlicensed = must NOT ship) ---"
grep -rli "whyashthakker" $V1 2>/dev/null || echo "  (none found — good, they were industries-only)"
echo

echo "--- Files with NO license field (must be fixed or cut) ---"
for f in $(find $V1 -name '*.md' 2>/dev/null); do
  grep -qi "^license:" "$f" || echo "  MISSING: $f"
done
echo
echo "================ END SWEEP ================"
