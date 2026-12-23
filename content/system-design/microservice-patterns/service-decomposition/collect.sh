#!/bin/sh
# How build/saleor.txt and build/istio.txt were made from the public repositories (22 December 2026).
# Run in an empty folder: sh collect.sh     Needs git and a network, loads about 40 MB, no file contents.
# SKIP=/tests/ sh collect.sh leaves the tests out of saleor.txt.
set -e
git clone -q --bare --filter=blob:none --shallow-since=2022-12-01 https://github.com/saleor/saleor.git saleor.git
git clone -q --bare --filter=blob:none --single-branch --branch release-1.5 --shallow-since=2019-01-01 \
    https://github.com/istio/istio.git istio.git

# One line "@hash year-month" per change, then the folders that we look at, each once. Changes without one are left out.
folders() { awk -F/ -v skip="${SKIP:-none}" -v years="$1" -v edge="$2" "$3"'
    /^@/ { head = substr($0, 1, 17); on = ($0 ~ " (" years ")-" && $0 !~ edge); split("", seen); next }
    on && (f = folder()) != "" && !(f in seen) { if (head) print head; head = ""; seen[f]; print f }'; }

git -C saleor.git log --no-merges --no-renames --name-only --abbrev=8 --format='@%h %cs' |
    folders '2023|2024|2025' none 'function folder(  i, f) {
        i = $2 == "graphql" ? 3 : 2; f = $i
        if ($1 != "saleor" || NF <= i || $0 ~ skip) return ""
        if (f !~ /^(account|attribute|checkout|discount|giftcard|order|payment|product|shipping|warehouse|core)$/) return ""
        return i == 3 ? "graphql/" f : f }' > saleor.txt
# The first two commits of 2 January 2019 are the edge of the clone and list every file, so they stay out.
git -C istio.git log --no-merges --no-renames --name-only --abbrev=8 --format='@%h %cs' |
    folders 2019 '60e69242|b292f675' 'function folder() { return NF > 1 && $1 ~ /^(galley|mixer|pilot|security)$/ ? $1 : "" }' > istio.txt
