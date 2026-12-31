#!/bin/bash
# sky.sh word... : search SkyDex list (offline copy) and GitHub code for ids or names
for w in "$@"; do echo "SkyDex '$w': $(grep -ic -- "$w" ./data/random/skydex/x_llms.txt) lines, page data $(grep -oi -- "$w" ./data/random/skydex/home.html | wc -l | tr -d ' ')"; echo "GitHub '$w': $(gh search code "$w" --limit 5 --json repository,path -q '.[]|.repository.nameWithOwner+"/"+.path' 2>&1 | head -5 | tr '\n' ' ')"; sleep 7; done
