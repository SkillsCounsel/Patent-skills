#!/bin/bash
# Download a patent PDF from Google Patents.
#
# Usage: bash fetch_patent_pdf.sh "<patent number>" "<destination folder>" [--check]
#   <patent number>: e.g. 10123456, US10123456, US 10,123,456 B2, US20190123456A1
#   --check: find the PDF link and check it is reachable, but don't download it.
#
# Reads https://patents.google.com/patent/US<number>, takes the PDF link from the
# page's citation_pdf_url tag, and saves it as "<destination>/US<number>.pdf".
# Prints the saved path on the last line ("OK <path>"), or "ERROR: …" and exits 1.
set -u

if [ $# -lt 2 ]; then
  echo "ERROR: usage: bash fetch_patent_pdf.sh \"<patent number>\" \"<destination folder>\" [--check]"
  exit 1
fi

# Normalize: drop spaces/commas/dashes/slashes and a leading "US", uppercase.
num=$(printf '%s' "$1" | tr -d ' ,./-' | tr '[:lower:]' '[:upper:]')
num=${num#US}
if ! printf '%s' "$num" | grep -Eq '^[0-9]+([A-Z][0-9]?)?$'; then
  echo "ERROR: '$1' does not look like a U.S. patent or publication number"
  exit 1
fi
dest="$2"
mode="${3:-}"
base=$(printf '%s' "$num" | sed -E 's/[A-Z][0-9]?$//')   # number without kind code
ua="Mozilla/5.0 (patent-analysis skill)"

# Granted patents: Google Patents wants no kind code (US10123456, not ...B2).
# Published applications: the kind code is needed (US20190123456A1).
# Try the number as given first, then without the kind code.
candidates="US$num"
[ "$base" != "$num" ] && candidates="$candidates US$base"
[ "${#base}" -ge 11 ] && [ "$base" = "$num" ] && candidates="$candidates US${base}A1"

pdf_url=""
for id in $candidates; do
  page_url="https://patents.google.com/patent/$id"
  html=$(curl -sSL --max-time 60 -A "$ua" "$page_url") || continue
  pdf_url=$(printf '%s' "$html" | grep -o 'name="citation_pdf_url" content="[^"]*"' | head -1 | sed 's/.*content="//; s/"$//')
  if [ -z "$pdf_url" ]; then
    # Fallback: any patentimages PDF link on the page.
    pdf_url=$(printf '%s' "$html" | grep -Eo 'https://patentimages\.storage\.googleapis\.com/[^"]+\.pdf' | head -1)
  fi
  [ -n "$pdf_url" ] && break
done
if [ -z "$pdf_url" ]; then
  echo "ERROR: no PDF link found at https://patents.google.com/patent/ for: $candidates (wrong number, or Google Patents has no PDF for it)"
  exit 1
fi
echo "Page: $page_url"
echo "PDF link: $pdf_url"

# Save under the PDF's own name, e.g. US10123456.pdf or US20190123456A1.pdf
out="$dest/$(basename "$pdf_url")"
if [ -s "$out" ] && [ "$mode" != "--check" ]; then
  echo "Already present."
  echo "OK $out"
  exit 0
fi

if [ "$mode" = "--check" ]; then
  code=$(curl -sSIL --max-time 60 -A "$ua" -o /dev/null -w '%{http_code}' "$pdf_url")
  size=$(curl -sSIL --max-time 60 -A "$ua" "$pdf_url" | grep -i '^content-length' | tail -1 | tr -dc '0-9')
  echo "HTTP $code, size ${size:-unknown} bytes (not downloaded)"
  [ "$code" = "200" ] && exit 0 || exit 1
fi

mkdir -p "$dest"
tmp="$out.part"
if ! curl -sSL --max-time 300 -A "$ua" -o "$tmp" "$pdf_url"; then
  rm -f "$tmp"
  echo "ERROR: download failed: $pdf_url"
  exit 1
fi
if [ "$(head -c 4 "$tmp")" != "%PDF" ]; then
  rm -f "$tmp"
  echo "ERROR: downloaded file is not a PDF: $pdf_url"
  exit 1
fi
mv "$tmp" "$out"
echo "OK $out"
