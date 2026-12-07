# Legal rules for patent analysis (U.S.)

Short, practical rules. Apply them; cite the patent/file history for facts, not this file.

Contents: §1 Claim construction (incl. 1.9 antecedent basis) · §2 Prosecution history · §3 Priority / effective filing date · §4 Prior-art dates · §5 Anticipation and point of novelty (no obviousness)

---

## §1 Claim construction

**Standard.** Issued patents in court and at the PTAB (IPR/PGR petitions filed on or after Nov. 13, 2018) are construed under *Phillips v. AWH Corp.*, 415 F.3d 1303 (Fed. Cir. 2005) (en banc): the ordinary and customary meaning a person of ordinary skill in the art (POSITA) would give the term at the time of the invention, read in light of the whole intrinsic record. (Pending applications at the USPTO use the broadest reasonable interpretation — not used here unless the user asks.)

**Order of evidence.** Intrinsic evidence first: (1) the claims, (2) the specification, (3) the prosecution history. Extrinsic evidence (dictionaries, treatises, expert views) is less reliable and cannot contradict the intrinsic record. Note when you use it.

### 1.1 Plain meaning is the default
Start from ordinary meaning. Narrow a term only for one of the reasons in 1.2, 1.3 or §2. Same term → same meaning across all claims of the patent (and normally across related patents in the same family).

### 1.2 Lexicography
If the spec clearly sets out its own definition ("as used herein, 'X' means …"), that definition controls, even if unusual. It must be clear; an example is not a definition.

### 1.3 Disavowal in the specification
The spec narrows a term when it clearly and unmistakably disclaims scope, e.g.:
- "The present invention is / includes / requires X" (describing the invention as a whole, not one embodiment).
- Repeated, consistent statements that the invention *is* X, or disparaging an alternative as the problem the invention solves.
"In one embodiment", "preferably", "for example" → not disavowal.

### 1.4 Don't import limitations from embodiments
Read claims in light of the spec, but don't limit them to the disclosed embodiments, even if only one embodiment is shown, unless 1.2/1.3 applies. Conversely, a construction that excludes the preferred embodiment is rarely correct.

### 1.5 Claim differentiation
If dependent claim 2 adds "wherein the X is Y", independent claim 1's "X" is presumed **not** limited to Y. A presumption only — it yields to clear spec/prosecution evidence.

### 1.6 Preamble
Usually not limiting. It is limiting if it supplies antecedent basis for terms in the body ("the widget" in the body refers back to "a widget" in the preamble), recites essential structure, or was relied on to distinguish prior art.

### 1.7 Means-plus-function (35 U.S.C. §112(f))
"Means for [function]" → presumed §112(f). Other words ("module", "unit", "mechanism", "element", "logic", "configured to") → §112(f) if the term does not recite sufficiently definite structure (*Williamson v. Citrix*, 2015). A §112(f) term covers the corresponding structure in the spec (for software: the disclosed algorithm) and equivalents. If no structure/algorithm is disclosed, the claim is indefinite — flag it.

### 1.8 Other canons
- "A"/"an" = one or more (unless context says otherwise). "Comprising" = open-ended; "consisting of" = closed; "consisting essentially of" = partly closed.
- Different words in the same claim presumptively mean different things.
- Order of method steps is not required unless logic or grammar requires it, or the spec directly or implicitly requires it.
- Terms of degree ("substantially", "about") need an objective standard in the spec (*Nautilus*, 2014) — flag if missing.

### 1.9 Antecedent basis (§112(b))
- **Rule.** A definite reference ("the X", "said X") must refer back to an element introduced earlier ("a X", "an X", "one or more X", "at least one X", "a plurality of X") in the same claim or in a claim it depends on (MPEP 2173.05(e)). An element introduced only in a sibling claim, or only later in the same claim, gives no antecedent basis.
- **Ordinals mark different elements.** "The third valve" has no antecedent if the claim chain introduces only a first and a second valve.
- **Inherent antecedent basis is fine.** "The outer surface of the sphere" needs no prior "an outer surface": every sphere has one (MPEP 2173.05(e); *Bose v. JBL*, Fed. Cir. 2001). Generic phrases ("the art", "the same") need none.
- **Minor wording variance** ("the assigned channel" referring back to "a channel … assigned") is usually not indefinite if a skilled reader can tell which element is meant.
- **Effect.** A missing or ambiguous antecedent makes the claim indefinite only if, read in light of the spec and file history, the claim fails to inform a skilled reader of its scope with reasonable certainty (*Nautilus v. Biosig*, 2014). A true defect, where no element exists for "the X" to refer to, is a serious indefiniteness risk. A court may correct an obvious error only if the correction is not subject to reasonable debate and the file history suggests no different reading (*Novo Industries v. Micro Molds*, Fed. Cir. 2003); otherwise a certificate of correction (35 U.S.C. §255, for minor applicant mistakes) or reissue is needed.
- **Dependent claims.** A defect in a dependent claim does not affect the independent claim, but it removes that dependent claim as a fallback position.

---

## §2 Prosecution history

### 2.1 Prosecution disclaimer (affects construction)
Applicant's arguments or amendments during prosecution narrow a claim term when they **clearly and unmistakably** disavow scope (*Omega Engineering v. Raytek*, 2003). Look for: "the claimed X does not …", "unlike Smith, the claimed X requires …", "Smith's X is not an X because …".
- Ambiguous or one-off statements → no disclaimer.
- Arguments made about one claim term apply to that term in every claim that uses it, and generally carry forward to continuations claiming the same term.
- An argument made to overcome a rejection binds even if the examiner did not rely on it.
- Examiner's statements (including reasons for allowance) do not by themselves disclaim scope, but if the applicant did not respond to them they are useful evidence of what the claims mean and what was considered novel.

### 2.2 Amendment-based estoppel (*Festo*)
A narrowing amendment made for a reason related to patentability presumptively surrenders all equivalents between the original and amended language (relevant to doctrine of equivalents, not literal scope). Record each narrowing amendment and its reason; it shows what scope was given up and, often, what the examiner required for allowance.

**Broadening amendments** (deleting a limitation, or a continuation filed with broader claims) surrender nothing. They do show the claim does not require the deleted feature, so the deleted feature cannot be read back into the claim.

### 2.3 Using the file history for novelty
- **Reasons for allowance**: the examiner's view of what the closest art lacks.
- **Winning arguments / amendments**: what the applicant said distinguishes the art. A point of novelty cannot reclaim scope the applicant gave up to get allowance.
- **Restriction/election**: shows how the claims were grouped; non-elected inventions are not claimed.
- **Terminal disclaimer**: indicates obviousness-type double patenting over a family member — the claims are not patentably distinct from that patent's claims. Note it.
- **Interviews**: summaries often say exactly what amendment the examiner agreed would overcome the art.

---

## §3 Priority / effective filing date

- Each **claim** has its own effective filing date (EFD): the filing date of the earliest application in the chain that provides **§112(a) written-description support for every limitation** of that claim, provided the chain is unbroken (copendency, specific reference to each earlier application).
- **Provisional** (§119(e)): claim gets the provisional date only if the provisional supports all limitations.
- **Continuation / divisional** (§120/§121): same spec as parent, so usually gets parent's date — still check claims added or amended later.
- **CIP**: claims that rely on matter added in the CIP get the CIP's filing date. Check limitation by limitation.
- **Foreign priority** (§119(a)): available only if the foreign application supports the claim; under pre-AIA it affects only the prior-art date analysis in limited ways — note it and flag.
- The patent's own claim to priority on its face is not proof of support. If the parent text is unavailable, mark the EFD `ASSUMED`.
- Written-description support means the earlier application shows the inventor possessed the claimed invention — not just that it would make it obvious. A genus claimed later is not supported by a single species disclosed earlier, unless the earlier text describes the genus.

---

## §4 Prior-art dates

### 4.1 AIA (claim EFD on or after March 16, 2013) — 35 U.S.C. §102
- **§102(a)(1)**: patented, printed publication, in public use, on sale, or otherwise available to the public **before** the claim's EFD.
- **§102(a)(2)**: U.S. patent, published U.S. application, or published PCT designating the U.S., naming another inventor, **effectively filed before** the claim's EFD (its own earliest supported priority date counts).
- **Exceptions §102(b)(1)**: disclosures by the inventor (or obtained from the inventor) made **1 year or less** before the EFD; and third-party disclosures after the inventor's own public disclosure of the same subject matter.
- **Exceptions §102(b)(2)**: (A) obtained from the inventor, (B) subject matter publicly disclosed by inventor first, (C) commonly owned / under obligation of assignment to the same person not later than the EFD (removes (a)(2) art only).

### 4.2 Pre-AIA (claim EFD before March 16, 2013)
- §102(a): known/used by others in the U.S., or patented/published anywhere, **before the invention date**.
- §102(b): patented/published anywhere, or in public use/on sale in the U.S., **more than 1 year before the U.S. filing date** (statutory bar — cannot be sworn behind).
- §102(e): U.S. patent / published application filed by another before the invention date.
- §102(g): prior invention by another (rare in analysis).
- Without evidence of an earlier invention date, use the EFD as the invention date and say so.

### 4.3 Practical rules
- Use the earliest date a reference qualifies under. For a patent reference that is not a printed publication before the EFD, check its own filing/priority date (AIA (a)(2) / pre-AIA (e)).
- A reference whose qualifying date is **on or after** the claim's EFD does not qualify. Set it aside. (Pre-AIA: the invention date may be earlier than the EFD, which can only remove more art, never add it — so using the EFD never wrongly excludes a reference.)
- Product/system prior art (e.g., a white paper, product release) needs a public-availability date with evidence. Note what the evidence is.

---

## §5 Anticipation and the point of novelty

**This skill tests anticipation (§102) only. Obviousness (§103) is out of scope:** don't combine references, don't discuss reasons to combine, and don't conclude that anything is "obvious". The report says so in a disclaimer.

### 5.1 Anticipation (§102)
A single qualifying reference anticipates a claim if it discloses **every** limitation, arranged as in the claim, expressly or inherently (inherent = necessarily present, not just possibly), and enables it. Rules for the comparison:
- **One reference at a time.** Two references are never added together, even if each discloses half of the claim.
- **Arranged as in the claim.** Elements scattered across unrelated embodiments of one reference, which the reference never puts together, do not anticipate.
- **Genus/species.** A specific example in the reference discloses a broader claim term that covers it; a broad (genus) disclosure in the reference usually does not disclose a specific claimed species.
- **Partly disclosed = not disclosed** for the missing part.

### 5.2 Point of novelty
- The claim is judged **as a whole**; "point of novelty" is a working summary of what separates the claim, as construed, from each qualifying reference reviewed. Say this in the report.
- **Breadth:** state it at the highest level of generality the claim language (as construed) supports — not at the level of the spec's preferred embodiment.
- **Novelty floor:** no single qualifying reference reviewed may disclose the chosen feature(s) as arranged in the claim. If a broader statement is disclosed by some reference, go narrower (claim-based features only) until no single reference discloses it.
- **Prosecution ceiling:** it cannot include scope the claim (as construed) does not cover, or that was disclaimed or surrendered during prosecution.
- **Combination of features:** the point of novelty may be two or more claimed features that no single reference shows together, even if each feature appears in some reference. Say so explicitly when that is the case.
- If one reference discloses the entire claim, report that the claim appears anticipated instead of inventing a point of novelty.
