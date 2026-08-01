# eHealth Africa Technical Assessment — Senior Coordinator, Data and GIS Analytics

Candidate submission. Attempted: **Part 2, Question 3** (digital form conversion) and **Part 3, Question 6** (capability building). **Part 1 was not attempted** — see "Scope" below.

## Repository structure

```
.
├── README.md                          (this file)
├── AI_USE.md                          (required AI-use disclosure)
├── requirements.txt                   (Python environment spec)
├── scripts/
│   ├── make_form.py                   (builds HH2026_XLSForm.xlsx)
│   ├── make_register.py               (builds constraint_register.xlsx)
│   └── make_codebook.py               (builds codebook.csv from the built XLSForm)
├── part2_household_survey/
│   ├── design_response_source.md      (source for the Part 2 section of WRITTEN_RESPONSES)
│   ├── WRITTEN_RESPONSES_source.md    (combined Part 2 + Part 3 written responses, markdown source)
│   └── media/                         (external CSVs referenced by the XLSForm via pulldata()/select_one_from_file)
└── part3_capacity_building/
    └── capacity_building_response_source.md
```

The rendered deliverables (XLSForm, constraint register, codebook, the combined written-responses document as .docx/.pdf, and the media CSVs) are in the zipped folder linked in the submission email, per the stated submission format. This repository holds the code and its markdown/source inputs so the outputs are reproducible from source, not just delivered as finished files.

## How to reproduce

```bash
pip install -r requirements.txt

cd scripts
python3 make_form.py          # -> HH2026_XLSForm.xlsx
python3 make_register.py      # -> constraint_register.xlsx
cp HH2026_XLSForm.xlsx .      # make_codebook.py expects it in the working directory
python3 make_codebook.py      # -> codebook.csv (reads HH2026_XLSForm.xlsx)
```

The combined written-responses document is generated from `part2_household_survey/WRITTEN_RESPONSES_source.md` via [Pandoc](https://pandoc.org/):

```bash
pandoc part2_household_survey/WRITTEN_RESPONSES_source.md \
  -o WRITTEN_RESPONSES.docx --toc --toc-depth=2 -V geometry:margin=1in
```

## Step that cannot be fully automated, and why

**XLSForm-to-XForm conversion validation was not run as part of this automated pipeline.** The environment this was built in has no network access, so `pyxform`/`xls2xform` could not be installed or run locally. The form was hand-checked for structural correctness (balanced `begin_group`/`end_group`/`begin_repeat`/`end_repeat` pairs, every `select_one`/`select_multiple` list resolving to a defined choice list, no duplicate field names — see the self-check described in the design response), then **actually deployed and validated against a live KoboToolbox server** by the candidate. That live deployment surfaced one real error not caught by the structural self-check (`select_one_from_file` combined with `search()` is unsupported on current KoboToolbox — see commit history and the design response for the fix). The tool and version validated with in the end is **KoboToolbox's own XLSForm importer/validator**, on the server the candidate deployed to; the conversion succeeded after the `search()` fix.

## Scope — what was and was not attempted

- **Part 2, Question 3** and **Part 3, Question 6** are complete, per the requirements in each question.
- **Part 1 (Question 1, campaign team tracking and coverage reconciliation) was not attempted.** The required data pack (a `tracks/` folder of 160 GPS log files, ~956,702 points) was not available in time to build and validate a reproducible ingestion pipeline against it to the standard the question requires. Rather than submit a rushed or partially-validated geospatial pipeline against data that could not be fully QA'd, this submission is a complete, defensible response to two of the three required parts rather than an incomplete or undocumented attempt at all three. This leaves the submission short of the stated "attempt one question from each part" structure, and is worth discussing directly in the walkthrough.

## AI use

See `AI_USE.md`.
