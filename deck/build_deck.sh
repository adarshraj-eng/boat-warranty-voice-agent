#!/usr/bin/env bash
# Prints deck.html to PDF with headless Chrome (Windows, Git Bash).
cd "$(dirname "$0")"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless --disable-gpu --no-pdf-header-footer --virtual-time-budget=6000 --user-data-dir="$TEMP/chr-deck" --print-to-pdf="$(cygpath -w "$PWD/Asha_boAt_Pitch_Deck.pdf")" "file:///$(cygpath -m "$PWD/deck.html" | sed 's/ /%20/g')" 2>&1 | tail -1

cp "$(dirname "$0")/Asha_boAt_Pitch_Deck.pdf" "$(dirname "$0")/../docs/deck.pdf"  # copy served by GitHub Pages, where links are clickable
