---
name: patent-analysis
description: Analyze a U.S. patent in light of its prosecution history (file wrapper), specification, prior art and priority date, and save a Markdown report with (1) claim interpretation of every independent claim grounded in the specification and prosecution history (including disclaimer/estoppel) and (2) the point of novelty of each independent claim, stated as the broadest reading that is still not anticipated (§102) by any single qualifying prior-art reference (obviousness is not assessed). Use whenever the user asks to analyze, construe, interpret or evaluate a patent or its claims, find a patent's point of novelty or inventive concept, review a file history / file wrapper / prosecution history, work out a claim's effective filing date, or assess claims against prior art — even if they don't say "point of novelty" or "claim construction".
---

# Patent Analysis

You produce one Markdown report about one patent. The report has two goals:

1. **Claim interpretation** — what each important term in each independent claim means, based on the claim language, the specification, and the prosecution history.
2. **Point of novelty** — for each independent claim, the *broadest* statement of what the claim adds over the prior art that still leaves the claim **novel** — not anticipated (§102) by any single prior-art reference that is earlier than the claim's priority date. Obviousness (§103) is **not** tested; the report says so in a disclaimer.

You work in small steps. Each step writes a notes file. The final report is assembled from the notes files. This way nothing is lost if your context fills up, and every conclusion has a source.

Before you start, read these two files (they are short):

- `references/legal-rules.md` — the legal rules you apply (claim construction, disclaimer, priority date, prior-art dates, anticipation and point of novelty). Re-read the relevant section when a step tells you to.
- `references/report-template.md` — the exact structure of the final report.

---

## HOW TO BEHAVE (read this first)

1. **Cite everything.** Every statement about the patent, the file history or a reference needs a pinpoint cite: spec `col. 5:12-30` or `¶ [0042]`; file history `Office Action 2020-03-04, p. 7`; prior art `Smith '123, ¶ [0031]` or `p. 4`. A conclusion with no cite is a guess, and guesses make the report useless to an attorney.
2. **Never invent.** If you cannot find something in the input files (a date, a parent application, an argument), write `NOT FOUND IN INPUTS` and list it in Open Issues. Do not fill gaps from memory — patent numbers, dates and quotes from memory are often wrong.
3. **Quote, don't paraphrase, the key text.** Claim language, definitions, applicant arguments, amendments and the examiner's reasons for allowance should be quoted exactly (short quotes). The legal effect depends on exact words.
4. **Write notes as you go.** Finish each step by saving its notes file. Do not keep findings only in your head.
5. **Decide, then move on.** For each question, think briefly, decide, record your confidence (High / Medium / Low) and the reason. Don't loop on "let me reconsider".
6. **Use the shell tool** for commands. Wrap every path in double quotes (paths often contain spaces).
7. **This is analysis for an attorney, not legal advice.** Say so once at the top of the report. Don't hedge every sentence.

---

## STEP 0 — Collect the inputs and set names

You need:

| Name | What it is | Required? |
|---|---|---|
| `PATENT` | The patent PDF (or text) | Yes. If it's not in the folder, download it (below). |
| `HISTORY` | Prosecution history: Office actions, responses/amendments, interview summaries, notice of allowance, restriction requirements, terminal disclaimers. Often one big "file wrapper" PDF, or several PDFs. | Strongly needed. If missing, ask once. If the user says go ahead without it, continue and mark every prosecution conclusion "No file history reviewed". |
| `ART` | Prior art references (PDFs) the user provides | Optional. You also use the art cited on the face of the patent and in Office actions, as far as its text is in the inputs. |
| `PARENTS` | Text of parent / provisional / foreign priority applications | Optional, but needed to test whether a claim really gets an earlier priority date. |

Set:

- `SKILL` = the folder this SKILL.md is in.
- `OUT` = `<patent number>_analysis` folder next to the patent file (e.g. `US11157147_analysis`).
- `REPORT` = `OUT/<patent number>_analysis.md`.

Create `OUT/text/` and `OUT/notes/`.

**If the patent PDF is not in the folder, download it.** First look for it: list the folder and its subfolders for a PDF whose name contains the patent number (with or without "US", commas, or the kind code, e.g. `US10123456.pdf`, `10123456.pdf`, `US 10,123,456 B2.pdf`). A file history (name contains "PH", "prosecution", "file history" or "wrapper") is not the patent. If none is found, run:

```bash
bash "SKILL/scripts/fetch_patent_pdf.sh" "<patent number>" "<the user's folder>"
```

The script reads `https://patents.google.com/patent/US<number>`, takes the PDF link from that page, and saves the PDF in the folder as `US<number>.pdf`. It accepts any common format of the number (`10123456`, `US 10,123,456 B2`, `US20190123456A1`). Its last line is `OK <path>`: that path is `PATENT`. If it prints `ERROR: …`, tell the user the error and ask for the PDF; don't try other websites. Mention in the report's "Inputs reviewed" that the patent PDF was downloaded from Google Patents.

## STEP 1 — Extract text (once)

For every PDF input:

```bash
swift "SKILL/scripts/pdf_to_text.swift" "<input.pdf>" "OUT/text/<short-name>.txt"
```

Pages are marked `===== PAGE n =====`. Pages marked `(OCR)` were scanned; numbers and quotes on them may have OCR errors, so double-check anything important against nearby text.

A large scanned file wrapper can take several minutes (every page is OCR'd); let it finish. If a text file already exists, skip it (you are resuming). If the input is already `.txt` or `.md`, copy it into `OUT/text/`. If two input PDFs have the same page count and the same documents (one scanned, one with a text layer), they are the same file history: use the one with fewer `(OCR)` pages and say so in the report.

Use `grep -n` on the text files to find things rather than reading whole files at once. Read the claims and the parts you need in full.

**Find documents in a long file history** with the page index (one line per page):

```bash
bash "SKILL/scripts/page_index.sh" "OUT/text/<file-history>.txt"
```

File histories are usually in **reverse** date order (Notice of Allowance first, application as filed last). Look for "Office Action Summary", "REMARKS", "AMENDMENTS TO THE CLAIMS", "Notice of Allowability", "Reason(s) for Allowance", "Terminal Disclaimer", "Interview Summary", "Notice of References Cited", "INFORMATION DISCLOSURE STATEMENT". Cite file-history pages as `<Document>, <date>, PH p. <PDF page>`.

**Patent layout tip:** the front page has filing date `(22)`, related U.S. application data `(60)/(63)`, foreign priority `(30)`, references cited `(56)`. The claims are at the END of the patent text, after "What is claimed is" / "I claim" / "We claim". Granted U.S. patents cite by column:line; published applications cite by paragraph `[0042]`.

**Column:line cites from extracted text:** column:line cites are always possible for a granted patent, so don't fall back to PDF pages. Each spec page has two columns. Their numbers appear on the page's first lines, either on one line (`25 26`) or on two separate lines (`25`, then `26`). The first spec page (the one with the title and "TECHNICAL FIELD" or "BACKGROUND") is columns 1 and 2 and often has no printed numbers. If a page's numbers are missing, count from a neighboring page: each page adds 2. The text of both columns is interleaved line by line: the left part of a line is the left column, the right part is the right column. Line numbers 5, 10, 15 … 65 appear in the middle of lines, between the two columns, and apply to both. Count from the nearest number to get the line. If you can't place a passage within ±3 lines, cite the column alone (`col. 17`).

## STEP 2 — Front-page facts and priority chain → `notes/01_priority.md`

Re-read `legal-rules.md` §3 (Priority date) and §4 (Prior-art dates).

Record:
- Patent number, title, assignee, filing date, issue date, application number.
- Every related application, in a chain table: number, filing date, relationship (provisional / continuation / divisional / CIP / foreign priority), and whether its text is in the inputs.
- AIA or pre-AIA: claims with an effective filing date on or after **March 16, 2013** are AIA (see §4).
- Terminal disclaimers (front-page notice or file history).

## STEP 3 — Claims → `notes/02_claims.md`

- Copy every **independent** claim exactly.
- Split each independent claim into labeled limitations: preamble `[1pre]`, then `[1a]`, `[1b]`, … one per element or step. Keep the exact words.
- List the dependent claims under each independent claim with a one-line summary of what each adds. Dependent claims matter: what they add is usually *not* required by the independent claim (claim differentiation, `legal-rules.md` §1.5).
- Flag any limitation written as "means for …" / "module for …" / "unit configured to …" with no structure — possible §112(f) (`legal-rules.md` §1.7).
- **Antecedent basis — check every claim, independent and dependent** (re-read `legal-rules.md` §1.9). Each definite reference ("the X", "said X") needs an antecedent ("a X", "an X", "one or more X", "at least one X", "a plurality of X") earlier in the same claim or in a claim it depends on — not in a sibling claim.
  1. Copy every claim, cleanly and exactly, into `OUT/notes/claims.txt`, one claim per paragraph, each starting with its number (`1. A method comprising: …`).
  2. Run the checker:
     `python3 -I "SKILL/scripts/antecedent_check.py" "OUT/notes/claims.txt"`
     It prints `OK`, `CHECK` (no antecedent, or wording differs) or `AMBIG` (several possible antecedents) for every reference.
  3. Review **every** `CHECK` and `AMBIG` line by hand and decide: **Defect** (no antecedent; or a different ordinal, e.g. "the third valve" when only a first and a second valve exist; or a reference only to a sibling claim), **Ambiguous** (two or more elements could be meant), **Minor wording variance** (e.g. "the adjusted flow rate" for "a flow rate … adjusted": the reader can tell which element is meant), or **Not an issue** (inherent antecedent, e.g. "the surface of the disk"; or a generic phrase).
  4. Also read each claim yourself for what the script cannot see: an antecedent that is grammatically present but points to the **wrong element** (e.g., "the second signal" said to come from "the first sensor" when the rest of the claim makes clear the second sensor produces it), and a term whose antecedent appears only **later** in the claim.
  5. Record a table in `notes/02_claims.md`: claim | reference | antecedent (claim and text) or "none" | classification | effect. Amendments often leave dependent claims pointing at removed or renumbered elements, so check claims touched by amendments with extra care (Step 5).

## STEP 4 — Specification → `notes/03_spec.md`

Read the abstract, background, summary and detailed description. Record, with cites:
- **Problem** the patent says the prior art had, and the **solution** it claims. The problem is often in the first paragraphs of the detailed description, not in the background; look there too before writing "not found".
- **Express definitions.** These control (§1.2). Don't rely on reading alone; definitions often hide in boilerplate near the end of the spec. Run:
  `grep -n -i -E "as used herein|intended to mean|refers to|is defined|shall mean|the term" "OUT/text/<patent>.txt"`
  Check every hit. "The use of the term 'based on' … is intended to mean 'based at least in part on'" **is** an express definition, and it broadens any claim that uses "based on".
- **Disavowal language**: "the present invention is / requires / must…", "unlike the prior art, the invention does not…", criticism of an alternative the patent then says it avoids (§1.3).
- **Embodiments** of each key claim term — and whether the spec says they are only examples ("in some embodiments", "for example").
- Statements of what is **new** or **important** about the invention.

## STEP 5 — Prosecution history → `notes/04_prosecution.md`

Re-read `legal-rules.md` §2 (Prosecution history).

1. Make a **chronological table** of every event: date, document, what happened (rejection grounds + references, claim amendments, arguments, interview, restriction/election, terminal disclaimer, allowance).
2. For each **rejection**: which claims, statute (§102 / §103 / §101 / §112 / double patenting), references, and what the examiner said each reference teaches (with cites).
3. For each **amendment** to a claim that became an issued independent claim: quote the added/deleted words (`[added text]` / `~~deleted~~`) and the reason given.
4. For each **argument** distinguishing prior art: quote the key sentence(s), and say which claim term it concerns.
5. Quote the **examiner's reasons for allowance** (Notice of Allowance). Note whether the applicant responded to them.
6. Build the **disclaimer / estoppel table**: for each amendment or argument → (a) term affected, (b) what scope was given up, (c) clear and unmistakable? Yes / No / Arguable, with reason, (d) effect on construction. An amendment that **deletes** a limitation broadens the claim and gives up nothing, but record it: it tells you what the claim does *not* require.
7. **Continuations and divisionals:** if the patent is a continuation or divisional, also review the **parent's** file history if it is in the inputs (it often is, in the same folder). Arguments and disclaimers about a shared claim term in the parent generally carry over (`legal-rules.md` §2.1), and the parent's reasons for allowance show what the examiner thought was new in the original claims. Tell the user if the parent file history is missing.
8. **If there was no prior-art rejection** (first-action allowance, or only double-patenting / formal rejections): say so plainly. Then there is no prosecution disclaimer, and the reasons for allowance are the main prosecution evidence of novelty. Don't invent arguments the applicant never made.

The prosecution history is often the best evidence of the point of novelty: it shows what the examiner thought the closest art lacked, and what the applicant had to say to get the claim allowed.

## STEP 6 — Effective filing date per independent claim → `notes/05_priority_per_claim.md`

Re-read `legal-rules.md` §3.

For each independent claim, walk back the chain from the earliest application. For each application whose text you have, check each limitation `[1a]`, `[1b]`, … for written-description support (cite where). The claim's effective filing date is the filing date of the **earliest** application that supports **every** limitation.

- If a parent's text is not in the inputs: assume the claimed priority date, label it `ASSUMED — parent text not reviewed`, and list it in Open Issues. Also note the next-later date that would apply if the assumption fails, because it may change which art qualifies.
- For CIPs, look especially at limitations that appear only in text added in the CIP.

## STEP 7 — Prior art qualification → `notes/06_prior_art.md`

Re-read `legal-rules.md` §4.

List every reference you have text for: (a) user-provided `ART`, (b) references applied in Office actions, (c) other references on the face of the patent if their text is available. For each:

| Reference | Date(s) that matter (publication; for patents/apps also effective filing date) | Qualifies against claim X? Under which provision | Exception that could remove it? | What it is about (1 line) |

A reference that does **not** qualify (too late) cannot be used to test the point of novelty. Say so and set it aside. If a reference qualifies only under an assumed priority date, mark it.

**If no reference text is in the inputs** (common: file histories list the cited art but don't include it), you cannot test novelty. For U.S. patents and published applications, download each reference with the same script into `OUT/art/` (`bash "SKILL/scripts/fetch_patent_pdf.sh" "<number>" "OUT/art"`), then extract its text as in STEP 1. For anything the script can't get (foreign or non-patent literature), ask the user once for the PDFs. If they can't provide them and you have a web tool, read each reference's public page (e.g., `https://patents.google.com/patent/<number>/en`) for its dates and disclosure. Record how much of each you actually read, and mark anything you did not read word-for-word as unverified. Never describe a reference from memory.

## STEP 8 — Claim construction → `notes/07_construction.md`

Re-read `legal-rules.md` §1 and §2.

Pick the terms that need construction for each independent claim: terms a reader could understand two ways, terms defined in the spec, terms touched by an amendment or argument, terms that the novelty depends on, and any §112(f) terms. Usually 3–8 terms per independent claim. Skip plainly ordinary words.

For each term, fill in:
- **Claim context** — how the term is used in this and other claims.
- **Specification** — definition, embodiments, disavowal (cites).
- **Prosecution history** — amendments/arguments touching it, and whether they are a clear and unmistakable disclaimer (cites).
- **Construction** — one sentence, as **broad as the evidence allows**: plain and ordinary meaning, narrowed only by (i) an express definition, (ii) a clear disavowal in the spec, or (iii) a clear and unmistakable prosecution disclaimer. Name which one if you narrow.
- **Confidence** High / Medium / Low, and the strongest alternative reading.

Don't import a limitation from a preferred embodiment into the claim. "The spec only shows X" is not by itself a reason to limit the claim to X (§1.4).

## STEP 9 — Map limitations against the prior art → `notes/08_art_map.md`

For each independent claim, make a table: rows = limitations (under your constructions), columns = each **qualifying** reference. Each cell: `Disclosed` / `Partly: <what is missing>` / `Not disclosed`, with a pinpoint cite. Use the examiner's mapping from Office actions as a starting point, but check it yourself against the reference text.

Then name the **closest reference** for each claim (the one disclosing the most limitations) and list the limitations it does not disclose.

## STEP 10 — Point of novelty → `notes/09_novelty.md`

Re-read `legal-rules.md` §5. This is the most important step. Do it separately for each independent claim.

**Scope: anticipation (§102) only.** Test the point of novelty against single references only. Do **not** combine references and do **not** decide obviousness (§103), even if a combination looks strong. Obviousness depends on judgment calls (reason to combine, predictability) that give different answers from run to run; anticipation is a yes/no comparison with one reference at a time. The report carries a disclaimer saying so (see `references/report-template.md`).

**Goal:** the broadest statement of what the claim adds over the art that keeps the claim **novel**. "Broadest" means: stated at the highest level of generality the claim language (as construed) supports. "Keeps the claim novel" means: **no single** qualifying reference discloses the candidate feature(s) as arranged in the claim, so no single reference can anticipate the claim.

Use the **breadth ladder**:

1. **Gap features — list them all before testing.** Go through the Step 9 art map row by row, and list **every** claim feature (limitation, or part of a limitation) that at least one qualifying reference does **not** disclose. Every such row of the art map must appear in the list; don't stop after the first few limitations. Each feature named in the reasons for allowance or in the applicant's winning arguments (Step 5) must be on the list too. Write the list in `notes/09_novelty.md` and number it (F1, F2, …).
2. **Single features first.** Each gap feature, stated alone, is one candidate. Write each as broadly as the claim words allow — use the claim's own terms, at the level of generality of your construction, without spec details that are not in the claim.
3. **Test it — one reference at a time.** For each candidate, go through every qualifying reference and ask: does **this one reference** disclose the candidate feature(s), expressly or inherently, as arranged in the claim? Cite where it does. Use the art map: a cell marked `Partly` counts as **not** disclosed for the missing part.
   - The candidate **survives** if no single reference discloses all of it.
   - The candidate **fails** if any one reference discloses all of it. Name that reference.
   - Prosecution: is this candidate broader than what the applicant gave up? You cannot define the point of novelty to include scope the applicant disclaimed or surrendered by amendment, or that the claim (as construed) does not cover.
4. **If every single feature fails** (each is disclosed by some reference), move to **pairs**: test every pair of gap features, and the combination named in the examiner's reasons for allowance. A pair survives if no single reference discloses **both** features. If no pair survives, try triples, and so on, up to the whole claim.
5. **Test every candidate at a level, then stop** (singles, then pairs, then triples…). At the first level where anything survives, finish testing **all** candidates at that level, then stop; don't go to the next level. Adding claim elements only narrows a candidate, so every candidate narrower than a surviving one also survives; don't test them.
   - **Several survivors at the same level:** report **each** as a point of novelty. Any one of them is enough to keep the claim novel over the art reviewed. List them broadest first: the one stated in more general terms, or with fewer words of claim limitation. Don't choose one over the others by preference or recommend one. Say which one(s) the examiner relied on in the reasons for allowance.
6. **Floor:** the point of novelty must come from the claim language as construed. If one reference discloses the **entire** claim, the claim is anticipated: do not borrow features from the spec that are not in the claim. Instead say: "No point of novelty survives on the inputs reviewed — the claim appears anticipated under §102 by [reference]", and explain.

Keep every rung in the notes, including the rejected ones and the reference that defeated them. The ladder is how an attorney checks your work.

Also record:
- **Why it is novel** — for each qualifying reference, the specific reason it does not disclose the point of novelty (cite). The reasons for allowance are useful support. Don't argue about combinations of references.
- **Vulnerabilities** — the best attack on the point of novelty under §102 (a single reference that comes close, a construction that would let a reference read on it, an assumed priority date, art not yet reviewed).
- **Confidence** High / Medium / Low.

Note: the law judges a claim *as a whole*; the "point of novelty" is a practical summary of what separates the claim from the art. Say this once in the report.

Also record the **fallback position**: the point of novelty plus one more claim limitation that the art reviewed does not disclose. It is what would still distinguish the claim if new art defeated the chosen rung.

**Same-scope claims:** if several independent claims recite the same steps (e.g., method, system and medium versions), analyze them once and say which claims it covers. Note any real difference (e.g., the system claim does not say which component performs a step).

## STEP 11 — Write the report → `REPORT`

Build `REPORT` from the notes files, following `references/report-template.md` **exactly** (same headings, same order, same tables). Fill every section. If a section has no content, write why (e.g., "No file history provided").

## STEP 12 — Check before you finish

Open `REPORT` and check each item. Fix anything that fails.

- [ ] Every independent claim has: limitations table, construction table, effective filing date, art map, breadth ladder, point of novelty, confidence.
- [ ] Every point of novelty uses the claim's own words and is no narrower than needed (the rung above it was shown to fail, with a cite).
- [ ] No reference dated after a claim's effective filing date is used against that claim.
- [ ] Every narrowed construction names its basis (definition / spec disavowal / prosecution disclaimer) with a cite.
- [ ] The definitions grep from STEP 4 was run, and every definition it found is in the Express definitions table.
- [ ] Every art-map feature that some reference lacks, and every feature in the reasons for allowance, was tested as a single candidate. Every candidate at the surviving level was tested, and every survivor at that level is reported as a point of novelty.
- [ ] The breadth ladder has no "fails" below a "survives" rung. Every "fails" names the **one** reference that discloses the candidate. If singles all failed, the gap-feature pairs and the reasons-for-allowance combination were compared.
- [ ] No obviousness (§103) conclusions or combinations of references anywhere in the point-of-novelty analysis, and the anticipation-only disclaimer is at the top of §8.
- [ ] Spec cites are col:line (not PDF pages).
- [ ] `antecedent_check.py` was run on all claims; every `CHECK`/`AMBIG` line is classified in the Antecedent basis table, and each Defect also appears under §112 issues and in Open Issues.
- [ ] Every `NOT FOUND IN INPUTS` and `ASSUMED` item is listed in Open Issues.
- [ ] Quotes are exact; cites are pinpoint.

Then tell the user, in 3–6 lines: where the report is, each independent claim's point of novelty in one sentence, and the biggest open issue.
