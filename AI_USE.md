# AI Use Disclosure

## Tool used

Claude (Anthropic), accessed via the Claude web/desktop chat interface, with its code-execution/file-creation tooling (a sandboxed Linux environment with bash, Python, and file read/write access).

## What it was used for

This submission was produced through an extended, iterative conversation with Claude, not a single prompt-and-paste. Specifically:

- **XLSForm construction (Part 2, Question 3).** I supplied the paper questionnaire, the reference data pack (settlement/ward/LGA hierarchy, staff roster, specimen label allocation, previous-round households), and the assessment brief. Claude drafted the XLSForm structure (survey/choices/settings sheets), the XPath expressions for constraints/relevance/calculations, the specimen label check-digit logic, the enumerator PIN sign-in mechanism, and the bilingual Hausa/English label content, via a Python build script rather than hand-editing a spreadsheet.
- **Defect analysis.** Claude identified the questionnaire's internal contradiction on the office-use eligibility column, the missing skip-instruction branch, the age-field mutual-exclusivity gap, the sentinel/measurement collision, the missing medicine code list, and — while designing the sign-in screen — a duplicate PIN in the supplied `staff_roster.csv`. I reviewed each and agreed with the reasoning before it was written up.
- **Real deployment debugging.** I uploaded the built form to KoboToolbox myself and hit a real deploy error (`select_one_from_file` combined with `search()` is not supported on the current Kobo server). I pasted the exact error back to Claude, it researched current KoboToolbox documentation and community reports to confirm the cause, and proposed and implemented the fix (`minimal autocomplete` appearance instead of the ward-cascading `search()`). This was not caught in advance by either of us; it surfaced only once I actually tried to deploy the form, and the fix is documented in the design response rather than silently applied.
- **Constraint register, codebook, test plan, deployment plan, fabrication-detection design, and data-protection section** were all drafted by Claude against the specific requirements listed in the assessment brief, then reviewed by me.
- **Part 3, Question 6 (capacity-building course design)** was drafted by Claude from the capability-assessment table in the assessment scenario — the competency framework, the 5-day course structure, the full Day 2 session artefact (facilitator guide, exercise brief, seeded-defect dataset, model answer), and the pre/post assessment instrument were all AI-drafted and then reviewed by me.
- **This repository's structure, commit history, and README** were assembled with Claude's help, organising the actual sequence of work (including the real Kobo bug fix as its own commit) into a reproducible build.

## What I did not use it for

I did not use Claude to fabricate or guess at data it did not have. Where a required input was missing (the GPS-track pack for Part 1, and the medicine code list referenced at question 4.13 of the household questionnaire), Claude flagged the gap rather than inventing plausible-looking data, and I decided how to handle each: Part 1 was not attempted in this submission for lack of the required data pack; the medicine code list gap is documented as an open item in the Part 2 defects register rather than filled in.

## My understanding of what was produced

I have read the constraint register, the defects list, the specimen label check-digit logic, and the course design in full, and can walk through and defend the reasoning behind each design decision in the live technical walkthrough, including the parts I would now do differently with more time (in particular: Part 1 was not attempted, and the Hausa translations in the form are working translations of mine and Claude's, not yet reviewed by a native speaker, as flagged in the design response itself).
