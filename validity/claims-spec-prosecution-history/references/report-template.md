# Report template

Copy this structure exactly into `REPORT`. Replace everything in `<angle brackets>`. Repeat the per-claim blocks (marked ↻) once per independent claim — or once per group of independent claims that recite the same steps (title the block, e.g., "Claims 1, 10 and 19"). Keep tables as tables.

Citation formats:
- Patent spec: `'<last 3 digits> patent, col. 5:12-30` (or `¶ [0042]` for published applications); figures `Fig. 3, ref. 120`.
- Claims: `claim 1 [1c]`.
- File history: `<Document type>, <YYYY-MM-DD>, p. <n>` (e.g., `Non-Final Rejection, 2020-03-04, p. 7`; `Applicant Response, 2020-06-01, p. 12`).
- Prior art: `<First-inventor surname> '<last 3 digits>, ¶ [0031]` or `col. 4:10-20` or `p. 4`.

---

```markdown
# Patent Analysis: <US X,XXX,XXX B2> — <Title>

| | |
|---|---|
| Assignee | <…> |
| Application No. / Filed | <…> / <YYYY-MM-DD> |
| Issued | <YYYY-MM-DD> |
| Independent claims | <e.g., 1, 11, 20> |
| Regime | <AIA / pre-AIA / mixed — per claim in §3> |
| Analysis date | <YYYY-MM-DD> |

**Inputs reviewed:** <list each file: patent, file history documents (date range), prior art references, parent applications>.
**Not reviewed / unavailable:** <list, or "None">.

> This is a technical-legal analysis prepared for review by a patent attorney; it is not legal advice. Claims are judged as a whole — the "point of novelty" below is a working summary of what separates each claim, as construed, from the closest prior art reviewed. It is tested for anticipation (35 U.S.C. §102) by single references only; obviousness (§103) is not assessed (see §8).

## 1. Executive Summary

| Indep. claim | Effective filing date | Point of novelty (one sentence) | Closest art | Confidence |
|---|---|---|---|---|
| <1> | <YYYY-MM-DD (basis)> | <…> | <ref> | <H/M/L> |

<2–5 sentences: the key construction issues, the most important prosecution events, and the biggest risk.>

## 2. Patent Overview and Priority Chain

**Problem addressed:** <…> (<cite>)
**Solution:** <…> (<cite>)

| Application | Filed | Relationship | Text reviewed? |
|---|---|---|---|
| <…> | <…> | <provisional / continuation / CIP / foreign / this patent> | <Yes/No> |

**Terminal disclaimer(s):** <over which patent(s), date, or "None found">.

## 3. Effective Filing Date per Independent Claim

| Claim | Effective filing date | Supporting application | Limitations checked / support cites | Status |
|---|---|---|---|---|
| <1> | <…> | <…> | <[1a] parent ¶ [0012]; [1b] …> | <Verified / ASSUMED — parent text not reviewed> |

<If ASSUMED: the fallback date and which references would newly qualify if the fallback applied.>

## 4. Specification Highlights

**Express definitions:**
| Term | Definition (quote) | Cite |
|---|---|---|

**Disavowal / "present invention" statements:**
| Statement (quote) | Cite | Term(s) affected |
|---|---|---|

**Key embodiments:** <short bullets with cites; say whether described as exemplary.>

## 5. Prosecution History

### 5.1 Chronology
| Date | Document | Event / substance |
|---|---|---|

### 5.2 Rejections and Responses
<For each round: rejection (claims, statute, references, examiner's mapping with cites) → applicant's amendments (quote added text in [brackets] / deleted in ~~strikethrough~~) and arguments (short quotes with cites).>

### 5.3 Reasons for Allowance
> "<exact quote>" (<cite>)

Applicant's response to reasons for allowance: <quote/cite, or "None found">.

### 5.4 Disclaimer and Estoppel
| Source (cite) | Term affected | Scope given up | Clear & unmistakable? | Effect |
|---|---|---|---|---|

## 6. Prior Art

<Source of each reference's text (input PDF / public web page) and how much of it was read; mark unverified findings.>

| Reference | Relevant date(s) | Qualifies vs. claims | Basis (§) | Exception? | Summary |
|---|---|---|---|---|---|

**Set aside (does not qualify):** <reference — reason>.

## 7. Claim Interpretation

### ↻ 7.<n> Claim <N>

| Label | Limitation (exact claim text) |
|---|---|
| [Npre] | <…> |
| [Na] | <…> |

**Dependent claims:** <claim — what it adds (claim-differentiation relevance)>.

| Term | Construction | Specification support | Prosecution history | Basis for any narrowing | Confidence / alternative reading |
|---|---|---|---|---|---|
| "<term>" | <…> | <cite> | <cite / "None"> | <plain meaning / lexicography / spec disavowal / prosecution disclaimer> | <H/M/L — alt: …> |

**Antecedent basis** (every claim in this group, independent and dependent; checker: `scripts/antecedent_check.py`, then reviewed by hand):
| Claim | Reference | Antecedent (claim: text) | Classification | Effect |
|---|---|---|---|---|
| <3> | "the third valve" | none (claim 1 introduces only a first and a second valve) | Defect | <§112(b) indefiniteness risk for claim 3; not a fallback> |
| <9> | "the adjusted flow rate" | claim 1: "a flow rate" | Minor wording variance | <none expected> |

<Then one line: "All other definite references (N checked) have proper antecedent basis." If there are no issues at all, say so with the count.>

**§112 issues:** <§112(f) terms and corresponding structure/algorithm; indefiniteness flags (including antecedent-basis defects above); or "None identified">.

## 8. Point of Novelty

> **Scope of this test — anticipation (35 U.S.C. §102) only.** The point of novelty below was tested only against single prior-art references, one at a time, to determine whether any one reference discloses the claimed feature(s) as arranged in the claim. No obviousness analysis under 35 U.S.C. §103 was performed: references were not combined, and no conclusion is expressed on whether the claims, or the point of novelty, would have been obvious. A claim found novel here may still be unpatentable as obvious over one or more of the references reviewed, alone or in combination.

### ↻ 8.<n> Claim <N>

**Limitation-by-art map:**
| Limitation | <Ref A> | <Ref B> | <Ref C> |
|---|---|---|---|
| [Na] | Disclosed (<cite>) | Not disclosed | Partly: <what's missing> (<cite>) |

**Closest reference:** <ref> — lacks <[Nc], part of [Nd]>.

**Breadth ladder:**
| Rung | Candidate point of novelty | Level (single / pair / …) | Result | Why (the ONE reference that discloses it, with cite; or "no single reference discloses it") |
|---|---|---|---|---|
| 1 | <…> | single | Fails | <disclosed by <ref> (<cite>)> |
| 2 | <…> | single | Fails | <…> |
| 3 | <…> | pair | **Survives** | <no single reference discloses both: <ref A> lacks …, <ref B> lacks …> |

**Gap features tested:** <F1 … Fn, every art-map feature that at least one reference lacks, including every feature named in the reasons for allowance.>

**Point(s) of novelty (Claim <N>):** <one or two sentences in the claim's own terms, at the surviving level. If several candidates survive at that level, list each one, broadest first, as "Point of novelty A / B / …": any one of them keeps the claim novel over the art reviewed. Mark the one(s) the examiner relied on. Say if a point is a combination of features that appear separately in different references.>

**Fallback position:** <point of novelty plus one more claim limitation that no reference reviewed discloses.>

**Why it is novel over each reference reviewed:** <one line per qualifying reference: which part of the point of novelty it does not disclose (cite). Reasons for allowance as support. No combinations.>

**Vulnerabilities (§102):** <the single reference that comes closest, a construction that would let it read on the point of novelty, priority-date assumption, art not reviewed, §112 risk.>

**Confidence:** <High / Medium / Low> — <reason>.

## 9. Open Issues and Assumptions

- <NOT FOUND IN INPUTS: …>
- <ASSUMED: …>
- <Recommended follow-up: obtain parent application X; search for art on feature Y; …>
```
