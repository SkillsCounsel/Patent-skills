#!/bin/bash
# Print the first 3 non-empty lines of every page of an extracted text file,
# one line per page. Use it to find documents inside a long file history
# (Office actions, Remarks, Notice of Allowability, claims as filed, IDS).
# Usage: bash page_index.sh "<file.txt>"
awk '
/^===== PAGE/ { if (hdr != "") print hdr " | " txt; hdr=$0; txt=""; n=0; next }
NF > 0 && n < 3 { txt = (n ? txt " | " : "") substr($0, 1, 70); n++ }
END { if (hdr != "") print hdr " | " txt }
' "$1"
