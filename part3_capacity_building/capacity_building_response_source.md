% Question 6 — Building Capability in the Counterpart Agency
% Capacity-building design based on the 21-staff assessment findings

\newpage

## 1. Reading the evidence before designing anything

**The self-rating/tested-knowledge correlation (r = 0.11) is the single most important number in this table, and it is not a footnote — it dictates the entire design.** A correlation this close to zero does not mean people are modest or falsely confident in one direction; it means confidence carries **no information** about who actually knows what. In practice this shows up as roughly equal numbers of people who are confident and wrong, and people who are unsure and right, scattered without pattern across the room. Three consequences follow directly:

- **Self-nomination into tracks or "skip this, I know it" opt-outs cannot be trusted.** Any design that lets participants sort themselves into a beginner/advanced split, or skip a module because they say they already know it, will misallocate roughly nine in ten people (given r≈0.11, self-report explains under 2% of the variance in actual knowledge). Placement must come from the pre-assessment score, not a show of hands.
- **Day one cannot open by asking the room what it wants or how experienced it is.** That question will get confident answers uncorrelated with the room's real starting point, and anchors the facilitator's expectations on the wrong baseline before a single fact is checked. Day one instead opens with the practical pre-assessment (§6) *before* any discussion of the agenda, framed explicitly as "this sets our starting line, not a test you can fail" — the framing matters because a room that is confidently wrong is a room primed to be defensive the moment it is shown otherwise.
- **The gap has to be surfaced gently but explicitly, early, or it undermines everything after it.** If people leave day one still believing what they believed walking in, the training reads to them as remedial and beneath them, and engagement collapses on day two. Pre-assessment results are returned individually (never ranked or posted publicly) with a short framing statement: composite scores in this range are typical for departments without prior structured GIS training, this is why the course exists, and the course is designed around exactly this starting point.

**A composite score of 36/100 alongside a 57% objective test mean is not two contradictory numbers — they measure different things and both matter.** The 12-item objective test measures recall/recognition of discrete facts; the composite score presumably aggregates applied competencies (workflow documentation among them, at 1.5/5). A cohort that can score 57% on "what is a shapefile" while scoring 1.5/5 on "can you document a workflow someone else could repeat" is a cohort with **declarative knowledge substantially ahead of procedural/applied capability** — exposed to concepts without ever having had to produce a real, checked work output. This shapes the whole course toward practice-and-production, not lecture (§3, hands-on ratio).

**Zero of twenty-one respondents having QGIS or ArcGIS access is the binding constraint on the entire programme, and it is a constraint on deployment, not on training design.** QGIS is free; a 0/21 access rate given a free, widely-used tool means the barrier is not cost but something upstream — locked-down government machines, no local admin rights, a network/firewall policy blocking the installer, or simply no working machines assigned to this function. **No amount of excellent five-day training produces capability if the trainees return to zero-access desks on day six.** This has two design implications: (a) the course runs on training-provided hardware with QGIS pre-installed, since nothing can be assumed about departmental machines, and (b) resolving the access barrier is a **parallel, tracked workstream starting in week one**, addressed in the 90-day plan (§7) — not an optional add-on, because if it is not resolved, everything taught has no application surface and the programme fails on its own terms regardless of how well the five days go.

---

## 2. Competency framework

Four proficiency levels, defined operationally (observable, checkable behaviour, not a self-assessed label) across five competency domains. A person's level in a domain is the **highest level at which every listed behaviour is demonstrated**, not claimed.

| Level | Name | Defining behaviour (general) |
|---|---|---|
| **L1** | Guided execution | Follows a documented, step-by-step procedure correctly when a facilitator or written SOP is present to check against. Cannot proceed if the procedure does not match the data in front of them. |
| **L2** | Independent execution | Carries out a standard, previously-taught procedure unsupervised on data resembling what was practised, producing a correct result without step-by-step checking. Cannot diagnose why a procedure fails on unfamiliar data. |
| **L3** | Adaptive practitioner | Recognises when a standard procedure is producing a wrong or implausible result, diagnoses why, and adapts it — without being told there is a problem to look for. |
| **L4** | Autonomous designer | Designs a new workflow, quality rule, or map product for a problem the department has no documented procedure for, and can teach L1/L2 staff to execute it reliably. |

**Domain-specific observable behaviours (excerpt — the full version is a departmental competency dictionary, given as an annex):**

| Domain | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| **Data cleaning** | Follows a checklist to fix listed error types in a file matching the training example | Cleans a new file of the same general type unsupervised, correctly and completely | Notices and correctly explains why an automated check flagged zero errors on a file that is actually still wrong | Writes the validation rule that would have caught it, adds it to the department's standard checklist |
| **Documenting a workflow** | Fills in a provided log template correctly for steps performed | Writes a workflow log from a blank template that a colleague can follow to the same output | Reviews a colleague's log, finds the missing/ambiguous step, and shows whether the stated result reproduces from the log alone | Designs the department's workflow-log template/standard itself |
| **Spatial analysis** | Executes a named operation correctly when told exactly what to do | Chooses and executes the correct operation unsupervised to answer a stated question | Notices a projection/CRS choice is producing a wrong distance and corrects it unprompted | Designs the analysis pipeline (CRS, join/buffer logic, validation) for a new departmental question from scratch |
| **Map production** | Produces a map matching a provided template exactly | Produces a map for a new dataset, choosing symbology/legend/scale unsupervised, for a stated audience | Recognises a map design misleads a specific audience and redesigns it | Sets the department's cartographic standards and trains others to them |
| **Tool proficiency (QGIS)** | Loads provided data, runs a named operation with the facilitator's steps visible | Loads own data, navigates the interface unsupervised for taught operations | Troubleshoots a tool error (wrong CRS on import, broken join key) unaided | Configures the tool/templates for a colleague, sets department conventions |

Given the composite score of 36/100, the realistic **course target is L1→L2 across all five domains for most of the cohort**, with L3 behaviours modelled but not expected reliably by day five (§3, §4).

---

## 3. Five-day course design

**Overall hands-on : instruction ratio — 75:25.** Directly justified by §1: this cohort's gap is applied/procedural, not conceptual (57% declarative recall vs 1.5/5 producing a documented, reproducible output), so more listening is the lowest-value use of five days this group has. Every session leads with a short demonstration, then puts hands on a keyboard immediately.

| Day | Theme | Learning outcomes (by end of day, participant can...) | Cognitive level |
|---|---|---|---|
| **1** | Foundations & diagnostic baseline | Load, inspect and describe a spatial dataset in QGIS; identify the CRS a dataset is in and explain why it matters for distance; complete the pre-assessment | Remember / Understand / Apply |
| **2** | Data cleaning and documenting a reproducible workflow *(weakest measured competency — highest priority)* | Identify and correct the five common error classes in a messy dataset; write a workflow log from a blank template a colleague can follow to reproduce the same output | Apply / Analyze |
| **3** | Spatial analysis fundamentals | Perform an attribute/spatial join; construct a buffer and interpret it in a projected CRS; identify an implausible distance/area result and explain a likely cause | Apply / Analyze |
| **4** | Map production and cartography *(strongest stated demand — engagement vehicle, not priority driver)* | Produce a map suited to a stated audience (technical vs decision-maker); critique a poorly-designed map and explain what it misleads | Apply / Evaluate |
| **5** | Integration and post-assessment | Complete an end-to-end mini-project (clean → analyse → map → document) from a raw dataset with no step-by-step instructions; present and defend one design choice | Analyze / Evaluate / Create (bounded) |

**Representative session detail (full timetable is an annex):**

| Day | Session | Duration | Exercise | Dataset |
|---|---|---|---|---|
| 1 | QGIS orientation: load, pan/zoom, inspect attributes | 90 min | Load three provided layers; worksheet on CRS/feature count/field meaning | Simplified settlement/ward/LGA layers |
| 1 | Pre-assessment (practical, individual) | 60 min | Fixed practical test, structure identical to post-assessment (§6) | Purpose-built assessment dataset, unseen |
| 2 | **Documenting a reproducible cleaning workflow** | 90 min | Full session built out below (§4) | Purpose-built messy settlement extract, 18 rows |
| 2 | Applying the log to a second, unseen file | 90 min | Same procedure, new file, log written with no worked example visible | Second messy extract, different specific errors |
| 3 | Joins and buffers | 120 min | Join a facility table to ward polygons by ward code; buffer facility points; identify facilities outside claimed catchment | Facility list + ward boundaries |
| 3 | CRS and why it changes the answer | 60 min | Repeat the buffer in EPSG:4326 vs a projected CRS, compare results directly | Same facility/ward data |
| 4 | Map composition for two audiences | 120 min | Produce two maps from the same output: technical peer-review vs one-page decision brief; facilitator critiques both against a rubric | Output of Day 3 |
| 5 | End-to-end mini-project | 180 min | Raw, messy dataset → cleaned + documented → one analysis → one map, produced independently | New raw extract combining Days 2-3 error types |
| 5 | Post-assessment + presentations | 90 min | Same structure as pre-assessment; each participant defends one design choice under questioning | Purpose-built assessment dataset (parallel form) |

---

## 4. What is deliberately not taught, and why

**Spatial statistics, remote sensing, web mapping/app development, and scripting/automation (Python, R, model-builder chains) are excluded entirely.** A five-day course promising all four alongside foundational GIS to a cohort scoring 36/100 composite and 1.5/5 on basic documentation would not be ambitious — it would guarantee nobody retains anything, because:

- Each presupposes foundational competencies this cohort does not yet reliably have (a join/CRS misunderstanding compounds inside a script the person cannot read or debug; remote sensing requires spatial-analysis fundamentals as a prerequisite, not a co-requisite).
- Given the self-rating/tested-knowledge gap (§1), exposing this population to advanced-sounding topics risks the worst outcome for it specifically: people who cannot yet document a manual workflow leaving with the confident but false belief they can now automate one — a belief that, given r≈0.11, will not self-correct.
- None are usable under the current software-access constraint anyway — several need tooling (Python environments, hosting) even further from what a locked-down desktop without QGIS could support.

These four are named to the cohort as **deferred, not withheld** — the department's next course, gated behind two things stated openly on day one: demonstrated independent (L2) performance across the five domains taught here, applied to real departmental work over the 90-day follow-up (§7), and enough resolution of the software-access constraint that there is somewhere to practise it.

---

## 5. Ninety-day plan after the course ends

**Addressing the software-access constraint (§1's binding constraint) — starts in week one, in parallel with the course, not after it:**
- Week 1: a formal written request from the programme to departmental IT/procurement, copied to the department head, asking specifically what blocks QGIS installation (admin-rights policy, a firewall on the download, no assigned hardware) — a diagnostic question, since the fix differs completely depending on the answer.
- Weeks 1-4: while that request is processed, the training laptops used for the course are left with the department as a shared pool, so there is at least one place to practise before individual access exists.
- By day 30: an explicit yes/no on the IT request, escalated further if still unresolved. Tracked as its own metric below, never folded into "training was a success."

**Applying skills to real departmental work:**
- Each participant is assigned one real, live departmental dataset within the first two weeks — e.g. clean and document one facility list actually used in departmental reporting, or produce one map that will actually be used in an upcoming departmental output — chosen jointly with their supervisor so it is real work, not a simulation of it.
- A 30-minute coaching check-in at day 30, 60 and 90 per participant (or small group, resourcing permitting), reviewing that real output against the §6 rubric — a review of actual work product, not a training refresher.

**Measuring whether capability transferred, not whether training was enjoyed:**
- The day-90 measurement is **not** a repeat of the classroom post-assessment — it is the same rubric (§6) applied to each participant's real departmental work product from the assignment above. This is the deliberate design choice that answers "did capability transfer to the job," as distinct from "did the participant perform well in a classroom on the last day of a course," which only answers whether the course worked as a course.
- Tracked at day 90, none of them a satisfaction score: (a) individual and department-mean rubric score on real work, versus the day-5 classroom post-assessment score, versus the original 36/100 baseline; (b) proportion of participants with functioning QGIS access, tied directly to the constraint identified in §1; (c) proportion of assigned real-work tasks completed to an L2 standard (§2) without escalation to a supervisor; (d) count of workflow logs submitted as part of *real* departmental work in the 90-day window — a workflow log that only ever appears inside a training exercise has not actually changed how the department operates.

\newpage

# Annexes

*The following two annexes fully develop items required by the question (the ninety-minute session and the assessment instrument). They are placed here, as annexes, to keep the body of the response within the six-page limit for the core argument and design.*

## Annex A: Full Session Artefact — Day 2, "Documenting a Reproducible Cleaning Workflow" (90 minutes)

Chosen for full development because it targets the weakest measured competency in the assessment (1.5/5) directly, and because a documented, reproducible workflow is the prerequisite every other domain in the framework depends on at L2 and above.

### Facilitator guide with timings

| Time | Segment | Facilitator actions |
|---|---|---|
| 0:00–0:10 | Framing | State the finding plainly and respectfully: "the assessment found this is the department's lowest-scoring skill, and it's the one everything else depends on — if I can't tell you exactly how I cleaned a file, no one can check my work, repeat it, or trust the map that came from it." No blame language; frame as the week's most valuable 90 minutes, not remedial. |
| 0:10–0:25 | Live demonstration | Facilitator cleans a *different* small messy file live, narrating every decision, writing the workflow log in real time on screen. Participants watch only. Facilitator deliberately makes one small narrated mistake (forgets to log a step) and shows how, without the log, no one can tell whether that step applied to all rows or just some — making the point experientially. |
| 0:25–0:55 | Guided practice | Pairs work the assessment dataset (below) with a semi-structured template (headings provided, content blank). Facilitator circulates, checking each pair's log against what they actually did — asking aloud of at least three pairs, "does this log let me reproduce your file." |
| 0:55–1:20 | Independent exercise | Each participant repeats the same dataset alone, from a blank template with no headings, timed. This is the graded component (rubric in §6). |
| 1:20–1:30 | Peer debrief | Participants swap logs (not files) with a neighbour and attempt to reproduce the neighbour's cleaned output from the log alone, no questions allowed. Show of hands on who could/could not; facilitator surfaces the one or two most common breakdowns below to the whole room. |

### Exercise brief given to participants

> You have a settlement extract with known problems. Your task is not just to produce a clean file — it is to produce a **workflow log** that another analyst, who has never seen the raw file, could follow exactly and get your same clean file as the result.
>
> State, in order: (1) what problem you found, (2) exactly what you changed to fix it (which rows, which values, from what to what), and (3) how you would check the fix was applied correctly. "Cleaned the duplicate settlement IDs" is not sufficient — state which IDs, how many rows, and the rule used to decide which duplicate to keep.
>
> 25 minutes for the graded, independent version. Use the blank template provided.

### Dataset specification

A purpose-built 18-row CSV, `settlement_extract_raw.csv`, columns: `settlement_id, settlement_name, ward_code, lga_name, longitude, latitude, target_population_under5`. Deliberately seeded defects, covering the error classes a departmental cleaning workflow needs to catch:

- 2 exact duplicate rows (same `settlement_id`, identical in every column) — tests whether they deduplicate at all.
- 2 rows sharing one `settlement_id` but *different* `target_population_under5` values — tests whether they notice a duplicate ID is not always a duplicate row, and document a resolution rule rather than guessing.
- 3 rows with inconsistent casing/whitespace in `settlement_name` ("Uztsimi", " uztsimi ", "UZTSIMI") that should resolve to one canonical value.
- 2 rows with an implausible coordinate (one swapped lat/lon, one clearly outside Bansara State's extent) — tests whether coordinates are checked against the known boundary rather than accepted at face value.
- 2 rows with a blank `ward_code` recoverable from the settlement name matching another row's ward — tests whether they fill forward using a documented rule rather than a silent guess.
- 1 row with a negative `target_population_under5` — tests whether they flag rather than silently correct it, since a negative population is not a plausible typo-fix, it is a signal the source record needs escalation.

### Model answer

Cleaned 15-row output (the 3 duplicate/erroneous rows above resolved to single correct rows), with a model workflow log at the expected standard, e.g.:

> "Rows 4 and 11 (settlement_id S00214) were exact duplicates in every column — kept row 4, deleted row 11. Rows 7 and 15 shared settlement_id S00390 but different target_population_under5 (88 vs 94) — could not resolve from the data alone; flagged both to the supervisor rather than guessing, kept the higher value with a note pending confirmation. settlement_name for S00214 appeared as 'Uztsimi', ' uztsimi ', 'UZTSIMI' across three rows — standardised to 'Uztsimi' (title case, trimmed), matching the settlement masterlist convention. Row 9's coordinates (11.01, 7.51) were swapped relative to the state's known extent (longitude approx. 7-9, latitude approx. 10-12) — corrected by swapping the two fields, verified the corrected point falls inside the state boundary. Row 12's ward_code was blank; settlement_name matched a settlement in ward W009 elsewhere in the file — filled forward using that match, logged as an inference, not a confirmed source value. Row 16 had target_population_under5 = -12 — not corrected; flagged for supervisor follow-up, since a negative value cannot be inferred, only queried at source."

### Common errors expected, and how the facilitator intervenes

| Common error | Facilitator intervention |
|---|---|
| Deletes duplicates without recording *why* one row was kept over the other | Ask directly: "if I gave your raw file to someone else, would they know to keep the same row you did, or might they flip a coin?" — redirect to writing the rule, not just the outcome |
| "Fixes" the negative population value (e.g. takes its absolute value) instead of flagging it | The most important intervention of the session: state plainly that a negative population is not a typo with an obvious correction, it is evidence the source data is wrong in a way analysis cannot repair — silently "fixing" it manufactures a number nobody actually reported. Directly rehearses the assessment's own stated principle: do not delete or silently correct records you cannot explain, flag them. |
| Writes a log describing what they *meant* to do generally, not what they actually did to specific rows | Ask them to hand the log (not the file) to a neighbour and see if the neighbour can name the exact rows affected — if not, the log is not reproducible |
| Standardises casing/whitespace without stating the *rule* used | Point to the settlement masterlist's own naming convention as the standard to match against, reinforcing that "clean" means "consistent with an agreed authority," not merely "tidy-looking" |

---

\newpage

## Annex B: Pre/Post Assessment Instrument

**Design principle: a practical, performance-scored test against a fixed rubric, administered as parallel forms before and after the course — never a self-report/confidence survey**, precisely because §1 established self-report is uninformative for this population.

- **Format:** individual, timed (60 minutes), computer-based (QGIS + a spreadsheet), closed-book except the department's own workflow-log template (a taught tool, not a crutch).
- **Parallel forms:** Form A (pre) and Form B (post) use structurally identical tasks on different but equivalent datasets, so participants cannot simply remember Form A's answers.
- **Items (5, one per competency domain), each scored 0-3 against a fixed rubric, not open judgement:**

| # | Domain | Task | Rubric (0 / 1 / 2 / 3) |
|---|---|---|---|
| 1 | Data cleaning | Clean a small dataset with 4 seeded error types | 0 = fixes none; 1 = fixes ≤2 of 4; 2 = fixes 3 of 4; 3 = fixes all 4 **and** correctly flags the one non-fixable error rather than fabricating a correction |
| 2 | Documentation | Write a workflow log for task 1, handed to another rater who attempts to reproduce the result from the log alone | 0 = rater reproduces no step; 1 = reproduces <50% of fixes; 2 = reproduces most, log omits ≥1 material step; 3 = rater reproduces the exact output from the log alone |
| 3 | Spatial analysis | Perform a stated join and buffer, report a distance-based answer | 0 = wrong operation; 1 = correct operation, wrong CRS (distance materially wrong); 2 = correct operation and CRS, minor error; 3 = fully correct, states which CRS and why |
| 4 | Map production | Produce a map of the analysis output for a stated audience | 0 = no usable map; 1 = map produced, missing legend/scale/appropriate classing; 2 = has required elements, mismatched to audience; 3 = fits the stated audience with a justified classification choice |
| 5 | Tool proficiency | Load an unfamiliar dataset into QGIS, answer 3 inspection questions (CRS, feature count, a field's meaning) unaided | 0 = cannot open/load; 1 = answers ≤1 of 3; 2 = answers 2 of 3; 3 = answers all 3 correctly |

- **Scoring:** total /15, rescaled ×100/15 onto the same 0-100 scale as the original composite score, so pre/post is directly comparable to the reported baseline of 36/100.
- **Inter-rater reliability:** items 1, 2 and 4 involve rater judgement; every script is scored independently by two raters against the descriptors above, and any item with a rating gap of one point or more is reconciled by a third rater before scores are finalised. This is what makes the instrument comparable across the two administrations, rather than dependent on which single rater marked it.
- **Deliberately excluded:** a satisfaction question, a confidence question, or any self-rating — because those measures produced the misleading r=0.11 finding in the first place, and repeating that mistake in the evaluation would hide exactly the improvement (or its absence) the programme needs to report honestly.

---
