#!/bin/bash
mapfile() { :; }; A=(); while read l; do A+=("$l"); done < s7/rand.txt; env/bin/python zget.py s7/r r "${A[@]}"
