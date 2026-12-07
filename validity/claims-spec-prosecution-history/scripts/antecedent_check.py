#!/usr/bin/env python3
"""Antecedent-basis checker for patent claims (helper, not a final answer).

Usage:  python3 -I antecedent_check.py "<claims.txt>"

<claims.txt> holds the claims, each starting on a new line with its number:
    1. An apparatus comprising: a housing; a first valve ...
    2. The apparatus of claim 1, wherein ...
A claim's parents are found from "claim N" / "claims N" / "any of claims N-M"
in its first 200 characters.

For every definite reference ("the X", "said X") the script looks for an
antecedent introduction ("a X", "an X", "one or more X", "at least one X",
"a plurality of X", "another X", "X" in the preamble after "A"/"An") earlier in
the same claim or anywhere in its parent chain. It prints one line per
reference:

  OK       claim 3  "the first valve"   <- "a first valve"
  CHECK    claim 3  "the third valve"   no antecedent found (different element: "a first valve")
  AMBIG    claim 5  "the sensor"        several candidates: "a first sensor", "a second sensor"

Treat CHECK and AMBIG lines as candidates to review by hand: a term may have
inherent antecedent basis (e.g., "the surface of the disk"), or may be a
generic phrase ("the art", "the same"). OK lines can also be wrong when the antecedent words match but
refer to a different element; spot-check them.
"""
import re
import sys

INTRO = r"(?:an?|one or more|at least one|a plurality of|plurality of|another|each|any|multiple|several|two or more)"
# Lookahead so a long capture never swallows the next "the"/"said".
DEFINITE = re.compile(r"\b(the|said)\s+(?=([a-z0-9][a-z0-9\-]*(?:\s+[a-z0-9][a-z0-9\-]*){0,5}))", re.I)
STOP = {
    "and", "or", "to", "of", "in", "on", "at", "by", "for", "from", "with", "that", "which", "wherein",
    "whereby", "is", "are", "be", "being", "has", "have", "comprising", "including", "based", "when",
    "into", "over", "via", "as", "than", "such", "within", "between", "using", "upon", "after", "before",
    "a", "an", "the", "said", "configured", "indicating", "triggering", "storing", "transmitting",
    "receiving", "assigning", "determining", "further", "if", "not", "each", "its", "their",
    "comprises", "includes", "contains", "consists", "has", "is", "was", "were", "will", "may", "can",
    "transmits", "receives", "stores", "assigns", "indicates", "causes", "performs", "uses", "sends",
    "where", "while", "during", "through", "against", "about", "per", "so",
    "transmit", "receive", "store", "assign", "indicate", "cause", "perform", "use", "send", "trigger",
    "include", "comprise", "determine", "provide", "generate", "enter", "return", "respond", "connect",
    "communicate", "execute", "operate", "must", "should", "would", "could", "shall",
}
ORDINALS = {"first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth",
            "primary", "secondary", "tertiary"}
# Phrases that never need antecedent basis.
GENERIC = {"art", "same", "like", "following", "method", "system", "apparatus", "claim", "claims",
           "invention", "user", "internet", "world", "time", "order", "extent", "number", "step"}


def load_claims(path):
    text = open(path, encoding="utf-8").read()
    parts = re.split(r"(?m)^\s*(\d{1,3})\s*[.)]\s+", text)
    claims = {}
    for i in range(1, len(parts) - 1, 2):
        claims[int(parts[i])] = " ".join(parts[i + 1].split())
    return claims


def parents(num, body):
    head = body[:200]
    out = []
    for m in re.finditer(r"claims?\s+(\d+)(?:\s*(?:-|to|through)\s*(\d+))?", head, re.I):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        out.extend(range(a, b + 1))
    return [p for p in out if p != num]


def chain(num, claims, seen=None):
    """Claim numbers in the dependency chain, root first, ending with num."""
    seen = seen or set()
    if num in seen or num not in claims:
        return []
    seen.add(num)
    result = []
    for p in parents(num, claims[num]):
        for c in chain(p, claims, seen):
            if c not in result:
                result.append(c)
    result.append(num)
    return result


def noun_phrase(words):
    """Trim a captured word run to the noun phrase (stop at the first stop word)."""
    out = []
    for w in words.split():
        lw = w.lower()
        if lw in STOP and out:
            break
        if lw in STOP:
            return []
        out.append(lw)
    return out


def _intro_hits(cand, text):
    """(intro text, number of modifier words) for each intro of the word list cand."""
    # Lookahead so overlapping intros are all tried: in "a valve in a second
    # housing", both "a valve in a second housing" and "a second housing" are seen.
    core = r"\b" + INTRO + r"\s+((?:[a-z0-9\-]+\s+){0,3}?)" + r"\s+".join(map(re.escape, cand)) + r"\b"
    pat = r"(?=(" + core + r"))"
    hits = []
    for m in re.finditer(pat, text, re.I):
        mods = m.group(2).lower().split()
        if any(w in STOP for w in mods):
            continue
        hits.append((m.group(1), len(mods)))
    return hits


def find_intros(phrase_words, text):
    """Match the reference against intros in the earlier text.

    Returns (kind, intros): kind is "full" (whole phrase introduced), "partial"
    (only part of it, e.g. "the adjusted flow rate" vs "a flow rate"),
    or "" (nothing found). Up to 3 modifier words may sit between the article and
    the phrase ("a removable first cover"), but not articles, prepositions or verbs.
    When several intros match, ones with no extra modifiers come first: "a valve"
    beats "a second valve" for "the valve".
    """
    hits = _intro_hits(phrase_words, text)
    if hits:
        plain = [h for h, k in hits if k == 0]
        return "full", list(dict.fromkeys(plain or [h for h, _ in hits]))
    # Partial: drop words from the end, then from the front (keep the head noun).
    tries = [phrase_words[:n] for n in range(len(phrase_words) - 1, 0, -1)]
    tries += [phrase_words[n:] for n in range(1, len(phrase_words))]
    ordinal_ref = [w for w in phrase_words if w in ORDINALS]
    for cand in tries:
        hits = _intro_hits(cand, text)
        if not hits:
            continue
        # A different ordinal is a different element: "the third valve" has
        # no antecedent in "a first valve".
        if ordinal_ref and not any(o in h.lower().split() for h, _ in hits for o in ordinal_ref):
            return "", list(dict.fromkeys(h for h, _ in hits))
        return "partial", list(dict.fromkeys(h for h, _ in hits))
    return "", []


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    claims = load_claims(sys.argv[1])
    if not claims:
        print("ERROR: no numbered claims found. Each claim must start a line with '1. ', '2. ' ...")
        sys.exit(1)
    counts = {"OK": 0, "CHECK": 0, "AMBIG": 0}
    for num in sorted(claims):
        ch = chain(num, claims)
        prior = " ".join(claims[c] for c in ch[:-1])
        body = claims[num]
        for m in DEFINITE.finditer(body):
            words = noun_phrase(m.group(2))
            if not words or words[0] in GENERIC or (len(words) == 1 and words[0] in GENERIC):
                continue
            # Skip "the method of claim N" style references.
            if re.match(r"(method|system|apparatus|device|product|medium|composition)s?\s+(of|according)", body[m.start(2):m.start(2) + 40], re.I) and m.start() < 60:
                continue
            ref = f'{m.group(1)} {" ".join(words)}'
            text_before = prior + " " + body[: m.start()]
            kind, intros = find_intros(words, text_before)
            if kind == "full" and len(intros) == 1:
                status, note = "OK", f'<- "{intros[0]}"'
            elif kind == "full":
                status, note = "AMBIG", "several candidates: " + ", ".join(f'"{h}"' for h in intros[:4])
            elif kind == "partial":
                status, note = "CHECK", f'wording differs from the closest intro: "{intros[0]}"'
            elif intros:
                status, note = "CHECK", f'no antecedent found (different element: "{intros[0]}")'
            else:
                status, note = "CHECK", "no antecedent found"
            counts[status] += 1
            print(f'{status:<6} claim {num:<3} "{ref}"  {note}')
    print(f"\nSummary: {counts['OK']} OK, {counts['CHECK']} CHECK, {counts['AMBIG']} AMBIG "
          f"across {len(claims)} claims. Review every CHECK and AMBIG line by hand.")


if __name__ == "__main__":
    main()
