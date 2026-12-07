# patent-analysis

A Claude skill that analyzes a U.S. patent in light of its specification, prosecution history, priority date and prior art cited by the examiner, and writes a Markdown report for review by a patent attorney.

The instructions are written step by step, with helper scripts for the mechanical parts, so that smaller models (e.g., Haiku or Sonnet) can follow them reliably.

## What the report covers

- **Claim interpretation.** Each independent claim is split into labeled limitations. Key terms are construed from the claim language, the specification (express definitions, disavowals, embodiments) and the prosecution history (amendments, arguments, prosecution disclaimer, reasons for allowance). For continuations and divisionals, the parent's file history is reviewed too.
- **Priority dates.** The effective filing date of each claim, checked limitation by limitation against the earlier applications in the chain. It also decides which prior art qualifies under AIA or pre-AIA rules.
- **Antecedent basis.** Every claim, independent and dependent, is checked for definite references ("the X", "said X") that are missing, ambiguous or pointing to the wrong element. A helper script finds the candidates and the model reviews each one.
- **Point of novelty.** For each independent claim, the broadest statement of what the claim adds that no single qualifying reference discloses. It is found with a "breadth ladder": single features first, then pairs, and so on. Every rejected candidate names the one reference that discloses it, so the reasoning can be checked.
- **Open issues.** Anything not found in the inputs, every assumption, and recommended follow-up.

Every statement carries a pinpoint citation: column:line for the patent, a document, date and page for the file history, and a paragraph or column for the prior art.

## Installation

Copy the `patent-analysis` folder into a Claude skills directory:

- for one project: `<project>/.claude/skills/patent-analysis/`
- for all your projects: `~/.claude/skills/patent-analysis/`

Claude loads the skill automatically when a request matches its description.

## Usage

Put the patent PDF and its file history (prosecution history) PDFs in one folder, plus any prior-art PDFs you want considered. Then ask, for example:

> Analyze US 10,123,456. The patent and its file history are in ~/Patents/US10123456.

- If the patent PDF is missing, the skill downloads it from Google Patents.
- U.S. references cited on the patent or in the file history are downloaded the same way when their text isn't provided.
- Foreign and non-patent references must be supplied by you.

The skill writes its output next to the patent:

```
US<number>_analysis/
├── US<number>_analysis.md   # the report
├── notes/                   # working notes for each step
├── text/                    # extracted text of every PDF
└── art/                     # downloaded prior-art PDFs
```

## Files

```
patent-analysis/
├── SKILL.md                     # step-by-step instructions
├── references/
│   ├── legal-rules.md           # claim construction, disclaimer, priority, prior-art dates, anticipation
│   └── report-template.md       # exact structure of the report
└── scripts/
    ├── pdf_to_text.swift        # PDF to text with page markers; OCR for scanned pages
    ├── fetch_patent_pdf.sh      # download a patent PDF from Google Patents
    ├── page_index.sh            # one line per page, to find documents in a long file history
    └── antecedent_check.py      # flag definite references that lack antecedent basis
```

## Requirements

- macOS. PDF text extraction and OCR use Apple's PDFKit and Vision frameworks through Swift (`/usr/bin/swift`, included with the Xcode Command Line Tools).
- Python 3.
- `curl`, plus internet access to download patent PDFs from Google Patents.

## Scope and limitations

- **Anticipation only.** The point of novelty is tested against single references only, under 35 U.S.C. §102. Obviousness (§103) is not assessed, and every report says so in a disclaimer.
- **No independent prior-art search.** The skill reviews the prior art you supply plus the references cited on the patent and in its file history. A point of novelty is only as strong as that set of references.
- **U.S. patents only.** The legal rules and citation formats follow U.S. law and practice.
- **Not legal advice.** The report is technical-legal analysis prepared for a patent attorney's review.
