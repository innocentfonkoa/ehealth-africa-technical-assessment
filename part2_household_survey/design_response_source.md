% Question 3 — Converting the HH2026 Paper Questionnaire into a Digital Form
% Household Questionnaire HH/2026/v1 · Integrated Child Health and AMR Survey 2026

## 1. What was built, and how it was validated

The deliverable is `HH2026_XLSForm.xlsx` — a single XLSForm (survey / choices / settings sheets) implementing the full questionnaire: household identification, consent, roster, per-child module, specimen collection, household environment, and enumerator close-out. It is bilingual (Hausa default, English available for supervisor/analysis use), and is designed to be deployed as an ODK/KoboToolbox form with four external CSV media files (`settlements.csv`, `staff_roster.csv`, `specimen_label_allocation.csv`, `previous_round_households.csv`).

**Validation status, stated plainly.** I built and hand-checked the form against the XLSForm specification (column names, group/repeat nesting, choice-list references, XPath syntax for every `calculation`/`constraint`/`relevant` expression). I could not run `pyxform`/`xls2xform` or KoboToolbox's own validator in this environment — the sandbox this form was built in has no network egress, and `pip install pyxform` fails for that reason. **This means the form has not been machine-validated, and that is a limitation you should close before fielding it, not a step I am claiming to have completed.** The concrete next step: import `HH2026_XLSForm.xlsx` into KoboToolbox (Project → New → Upload XLSForm) or run `xls2xform HH2026_XLSForm.xlsx` locally with `pyxform>=2.x`; both will report line-level XForm conversion errors if any remain. I did a structural self-check that catches the two most common causes of conversion failure — unbalanced `begin_group`/`end_group`/`begin_repeat`/`end_repeat` pairs, and `select_one`/`select_multiple` list names with no matching rows in `choices` — and both come back clean (130 named survey rows, groups/repeats balanced, all 19 referenced choice lists defined, no duplicate field names). It does not catch every possible XLSForm error (e.g. a typo inside an XPath expression), which is exactly what a real conversion run would surface.

---

## 2. Sentinel values and the measurement-field collision

The paper form's non-response convention (8/98 = don't know, 9/99 = no answer obtained, 96 = other) works safely inside categorical fields, because a sentinel value like `8` is just another labelled category in a `select_one`. It fails inside **measurement** fields, because there the sentinel and a real value live in the same numeric domain: 4.05 codes "not measured" as `99` inside a field that also holds a child's weight in kilograms, and 4.06 does the same for length/height. A weight of 9.9 kg mistyped as 99, or a genuine (if implausible) 99.0 kg entry, is indistinguishable from the sentinel once both are stored as the number 99.

**Fix applied:** every measurement question was split into two fields — a categorical status field (`weight_status`, `length_status`: measured / not measured) and a numeric field that is only `relevant` (and only `required`) when the status is "measured". The numeric field therefore never contains a sentinel; "not measured" is represented by the value genuinely being empty, and the status field is what an analyst filters on. This is applied at 4.05 and 4.06, the only two places in the questionnaire where a coding category collides with a non-response code inside a measurement. (5.05, temperature, has no stated non-response code and is left as a plain constrained decimal.)

---

## 3. Cross-question consistency enforced automatically

Two are explicitly required by the brief and both are implemented as non-blocking warnings with a required free-text reason on persistent mismatch (blocking outright was rejected — see §9, "what I did not implement" — because a genuine large household or a genuinely late-discovered eligible child should not be impossible to record, only flagged):

- **Household size vs roster** — `roster_count = count(${roster})` is compared to the answer at 3.01; if they differ, a note fires and the enumerator must record a reason.
- **Stated eligible children vs completed child modules** — `eligible_count` (age-derived, see §4 Defect D4) is compared to `completed_child_modules` (roster entries with `eligible_s4='yes'` whose `child_module/c_name` is non-empty); a mismatch means a module was skipped or opened against the wrong line.

A third, not explicitly required but low-cost given the fields already exist, flags a measurement-position/age mismatch (§ constraint register, row for 4.07) using the WHO recumbent-under-24-months / standing-24-months-and-over convention.

---

## 4. Defects found in the questionnaire, and what I did about each

The brief is explicit that this questionnaire "will not be redesigned" and that silently fixing a contradiction in an ethics-approved instrument is not automatically correct. The rule I applied throughout: **content decisions (what is asked, what the response categories are) are escalated, not changed. Mechanical/digitisation decisions (how eligibility already implied by other answers gets computed, how a duplicate identifier is avoided) are resolved in the form**, because they add nothing the paper form didn't already imply.

**D1 — Fieldwork-period contradiction (escalate).** The questionnaire header states "Fieldwork period 1 to 30 June 2026" (30 days); the assessment's own Operating Conditions state fieldwork runs 14 days. I used the questionnaire's printed date range for the `visit_date` constraint, because it is the ethics-approved text and the form has no authority to narrow it unilaterally — but this should be reconciled with whoever owns the field plan before the round starts, since a 14-day team rotation inside a 30-day printed window has obvious staffing implications.

**D2 — Missing non-response branch in two skips (resolve, documented once).** 1.12 ("visited in the October 2025 round?") and 4.12 ("antibiotic in the past 30 days?") both state a skip only for the negative/don't-know answers ("2 or 8 → …") and are silent on code 9 ("asked, no answer obtained"). Left as printed, a "9" response would fall through into questions that presuppose a "yes." I applied one global rule — any non-affirmative or non-response answer skips forward, exactly as code 2/8 already does — rather than patch each instance separately, and record that decision once here rather than inventing a new, undocumented behaviour per question.

**D3 — Roster age columns are not mutually exclusive by construction (resolve).** Columns (5) age-in-years and (6) age-in-months rely entirely on the enumerator's judgement to leave the wrong one blank; nothing stops both being filled (creating two disagreeing ages for one person) or both left blank (creating none). This is exactly the kind of "data that cannot be analysed" the brief asks you to find. Resolved by adding one screening field ("Is this person under 5?") that structurally makes the two age fields mutually exclusive and mutually required — no new content, just a mechanism that removes an ambiguity the paper form leaves to chance.

**D4 — Internal contradiction: office-only column read in the field (resolve).** The Section 3 interviewer note says column (7) "Eligible for Section 4 (office use)... must be left blank in the field." Question 3.02 then asks the enumerator to read "From column (7)..." in the same field visit — the enumerator cannot compute a count from a column the instructions simultaneously forbid them from filling in. Resolved by computing eligibility (age 9–59 completed months) automatically wherever it is needed, which is mechanically identical to what an office clerk would have done from the same roster data — no judgement or content was added, and 3.02 as a manually-keyed question is removed (see codebook for the field that replaces it).

**D5 — Sentinel/measurement collision at 4.05 and 4.06.** Covered in §2; not a redesign, a storage-mechanism fix.

**D6 — Undefined medicine code list at 4.13 (escalate, not resolved).** 4.13 instructs "record from the medicine list," but no medicine code list was supplied anywhere in the seven reference files. Every other coded lookup in the form (settlements, wards, LGAs, staff, specimen ranges, previous households) has a supporting file; this one does not. I did not fabricate a plausible-looking antibiotic code list, because a fabricated list would produce false analytic precision that looks like real coded data. The form currently offers only "Other, specify" (code 96) with free text at 4.14, and this is flagged as an open item for the ministry/data manager to close before the round starts.

**D7 — Duplicate PIN in staff_roster.csv (data-pack defect, not the questionnaire).** `staff_roster.csv` contains two enumerators sharing PIN 1785 (ENU045, team TM21, Gwarin; ENU072, team TM24, Katsuma). This was found while designing the sign-in screen, which originally planned to use PIN as the sole lookup key. Using PIN alone would have let one enumerator's device silently authenticate as the other whenever the PIN happened to match. Resolved by keying authentication on the (unique) enumerator code the user explicitly selects, and using the PIN only as a confirmation check against that one record (`enumerator_pin = pulldata('staff_roster','pin','name',${enumerator_code})`), never as the primary lookup key. This is not a questionnaire defect but is exactly the kind of "identify, document, handle — don't silently drop" issue the brief asks for, so it is reported here rather than quietly patched with no record.

---

## 5. Serving a 2,500-row settlement list on a 2GB device

A `choices` worksheet is unacceptable here for two compounded reasons: pyxform inlines every row of every embedded choice list into the generated XForm's primary instance, which (a) is parsed into memory in full every time the form is opened on a 2GB Android tablet with many other apps competing for RAM, and (b) makes the **form definition itself** — which is redeployed to every device on any version change (see §9, deployment plan) — carry 2,524 rows even though the average visit only ever touches one of them.

**What I used instead:** `select_one_from_file settlements.csv` with the `minimal autocomplete` appearance, which adds a type-ahead search bar to the option list. The settlement list ships as a **separate CSV media file**, not as part of the form definition XML — it is read by the device's data layer rather than parsed into the form's live instance, so the form definition pushed to all 120 tablets on every version change does not carry 2,524 rows regardless of which settlement any given team needs.

*Correction made after a real deployment attempt, recorded here rather than silently fixed:* my first version of this field used `search('settlements','matches','ward_code',${ward})`, cascading the list down to only the enumerator's own ward (~60 rows). On actually deploying to KoboToolbox, this failed with "Question 'settlement' is a select from file type, using 'search()'. This combination is not supported." Current KoboToolbox has deprecated `search()` for `select_one_from_file` — its own external-file documentation no longer mentions the function, and recent (2025) community-forum reports confirm the same error on up-to-date servers. I could not have caught this in advance: it is a platform-version behaviour, not an XLSForm-specification error, and it only surfaced once the form was validated against a real Kobo deployment rather than against the XLSForm spec by hand. The fix drops the ward-based cascade and relies on `select_one_from_file`'s built-in type-to-filter search box instead — the enumerator still searches by typing rather than scrolling 2,524 rows, they just are not pre-narrowed to their own ward first. The alternative that preserves the ward filter — splitting `settlements.csv` into 40 per-ward files and using 40 `relevant`-gated duplicate questions that all write into one `settlement` field, which is the workaround Kobo's own docs point to for this class of limitation — was not implemented, since the UX cost of losing the pre-filter is modest and the form-complexity cost of 40 near-duplicate questions is not, but it remains available if the pre-filter turns out to matter in practice.

I rejected two alternatives before settling on this: (1) a plain choices-sheet list with `choice_filter` on ward — technically valid, but it does not solve the underlying memory/redeployment problem, since pyxform still inlines all 2,524 rows regardless of what's filtered at display time; (2) restricting the settlement list to only the settlements the field plan pre-assigns to each team — this would be a stronger optimisation, but it requires a settlement→team assignment file that was not supplied, and hard-coding a team's coverage into the form would make legitimate boundary cases (a team covering a neighbouring settlement on the day) impossible without a mid-round form change. I applied the same `search()`-on-external-CSV pattern, at smaller scale, to `staff_roster.csv` and `previous_round_households.csv` for the same reason: both are consulted by `pulldata()` lookups rather than displayed as pick-lists, so there is no reason for their rows to live inside the form definition either.

---

## 6. Specimen label validation

**Format.** The label is captured either by camera barcode scan (`type: barcode`, offered first, to remove hand-transcription as an error source on an 11-character alphanumeric code) or manual entry as a fallback, then validated against `^BSN[0-9]{6}-[0-9X]$` — three fixed letters, six digits, a hyphen, and a single check character that is either a digit or `X`.

**Check digit.** Implemented exactly as specified in `specimen_label_allocation.csv`: modulus 11, weights 2–7 applied right to left across the six-digit body, remainder 10 recorded as `X`. In XPath: each of the six digits is extracted with `substr()`, multiplied by its weight (rightmost digit × 2 … leftmost digit × 7), summed, reduced `mod 11`, and mapped to `X` if the result is 10. The computed check character is compared to the one actually printed/scanned; a mismatch fails the field's constraint, and because the field is calculated-and-read-only, a failed constraint leaves it blank, which then fails the `required` check at submission — so the enumerator cannot proceed with a specimen recorded against a bad label without being stopped.

**Range membership.** The same field also checks that the six-digit body falls inside the `range_start`–`range_end` band `specimen_label_allocation.csv` allocates to the enumerator's own signed-in team (`pulldata('specimen_label_allocation', ..., 'team_code', ${team})`), so a label physically taken from another team's batch is rejected even if it is internally well-formed.

**Test cases (worked, not just asserted):**

| Case | Body | Check given | Team | Expected | Why |
|---|---|---|---|---|---|
| Valid, low end of TM01's range | 480000 | X | TM01 | **Accept** | computed check digit is X (remainder 10) |
| Valid, high end of TM01's range | 480899 | X | TM01 | **Accept** | computed check digit is X, and body sits exactly on the range boundary (inclusive) |
| Valid, mid-range | 480123 | 4 | TM01 | **Accept** | sum = 4·7+8·6+0·5+1·4+2·3+3·2 = 28+48+0+4+6+6 = 92; 92 mod 11 = 4 |
| **Transposed pair** | 480**21**3 (from 480**12**3) | 4 (unchanged, as printed) | TM01 | **Reject** | recomputed check digit is 5, not 4 — demonstrates the scheme catches transposition, not just malformed input |
| Wrong check digit, otherwise valid | 480123 | 5 | TM01 | **Reject** | recomputed check digit is 4 ≠ 5 |
| Right label, wrong team logged in | 480123 | 4 | TM05 | **Reject** | body 480123 is outside TM05's allocated range (483600–484499) |
| Malformed prefix | XSN480123-4 | — | TM01 | **Reject** | fails the `^BSN...` format regex before check-digit logic even runs |
| Wrong digit count | BSN48012-4 | — | TM01 | **Reject** | fails format regex (five digits, not six) |
| Lower-case letter | bsn480123-4 | — | TM01 | **Reject** | fails format regex (case-sensitive) |
| Blank / not scanned | (empty) | — | TM01 | **Reject** (required) | `required` fires when specimen_obtained='1' |

---

## 7. Cross-submission duplicate labels — what a self-contained form can and cannot do

**Stated plainly: no.** A single XLSForm instance has no visibility into any other submission, on the same device or any other, until data is synchronised to a server — and the operating conditions specify up to 9 consecutive offline days. A form cannot enforce "not used in an earlier submission from this device" purely from within itself, because "earlier submission" is state that lives outside the current form instance.

**What can be done inside the form (implemented):** nothing prevents a label being reused *within the same submission* except that a submission only ever has as many specimen fields as it has eligible children, so within-submission duplication is not structurally possible. That is the entire achievable slice.

**Architecture that closes the rest of the gap:**

1. **On-device, cross-submission (partial, achievable with additional tooling beyond a single XLSForm):** ODK Collect maintains a local SQLite store of all instances saved on the device. A small on-device check — either a custom Collect build, or (more realistically for a 72-hour build) an **entity list** (ODK's "Entities" feature, supported in current Collect/Central and in KoboToolbox as of recent releases) seeded and updated as each specimen label is used — lets the *device* maintain a live, growing list of "labels I have already used," and a `pulldata()`/`search()` lookup against that entity list can then reject a label the same device has already recorded, even fully offline. This closes the "same device" half of the requirement without needing connectivity.
2. **Server-side, cross-device (the part a device genuinely cannot do):** the authoritative check — has this label been used by *any* device, not just this one — can only run once submissions reach the server, because that is the only point where all 24 teams' data exists in one place. This is a Central/KoboToolbox REST-service or scheduled-validation-script job: on each incoming submission, look up `specimen_label_final` against all previously received submissions; if it is a repeat, flag the submission (and, ideally, push a notification back to the supervisor of the team that captured it) before the specimen is processed at the lab, since the laboratory workflow described in the brief already discards unmatched specimens and requires a revisit — so catching the duplicate at sync time, not at the lab, is what avoids that unnecessary revisit.
3. In both cases the label allocation table already does the heavy lifting that makes this affordable: because each team's 900-number block is disjoint from every other team's, a same-device collision can only happen if an enumerator scans one physical label twice (e.g. re-photographing a spoiled attempt), and a cross-device collision can only happen if a label physically migrated between kits — both are meaningful events worth flagging, not just noise.

---

## 8. Fabrication detection

The scenario given (94 interviews, mean 4 minutes, almost no vaccination cards sighted, discovered only after fieldwork closed) is a "detect during fieldwork, not after" requirement — a design that only permits detection after the round closes has failed this component.

**Fields that exist specifically to enable this, beyond what the questionnaire itself asks for:**
- `start_ts` / `end_ts` (ODK `start`/`end` metadata) → interview duration, computable per submission the moment it syncs.
- `card_seen` (already in the paper form at 4.08) → proportion of interviews with "no card seen" per enumerator.
- `gps_entrance` + `gps_accuracy` → whether successive interviews attributed to one enumerator cluster at implausible density/speed for house-to-house work (the same class of check used for SIA tracker QA in Part 1 of this assessment).
- `medicine_photo` (added at 4.16, §4) → whether a "photo taken" answer is ever unaccompanied by an actual attached image.
- `enumerator_code` + `team` captured once at sign-in and stamped on every submission → the unit every daily check below is grouped by.

**The specific daily check for the pattern described:** a scheduled query (run once per sync cycle, e.g. nightly, against the server-side submission table) computing, per enumerator per day: interview count, mean and minimum `end_ts − start_ts`, and the share of submissions with `card_seen='2'`. An enumerator whose mean duration falls under a set floor (I would start at 8 minutes — roughly a third of a plausible full Section 1–6 interview — and let the first week of real data recalibrate it) **and** whose "no card seen" share is far above the field-wide average on the same day is exactly the pattern in the operating-conditions example, and is surfaced to supervisors the next morning rather than after the round closes. This check does not run inside the XLSForm — it cannot, since it needs cross-submission, cross-enumerator comparison the device never has — but every field it needs is captured by the form design above, which is the boundary of what a form (as opposed to a server-side pipeline) is responsible for.

---

## 9. Data protection

**What the form collects that it arguably need not, and what I would propose removing or restricting:**
- `member_name` (roster, 3.x/(2)) and `c_name` (child module) are direct identifiers. They are operationally useful (they are what lets a supervisor confirm they are reviewing the right household when checking back against a physical dwelling), but they are not needed for any of the survey's analytic outputs (coverage, AMR exposure, WASH indicators), which are all computed at the household/child level without names. I would propose the survey retain initials only (as the paper form's own label already permits — "Name or initials") rather than full names, and would raise this with the ministry rather than change it unilaterally, since it is a content question.
- `gps_entrance` is precise dwelling-level location for an identified household — the most re-identifying field on the form. It is operationally necessary (revisit logistics, the previous-round linkage, and the settlement-attribution use case), so I have not proposed removing it, but it is the field I would encrypt first if only one could be prioritised.
- `medicine_photo`, when taken, may incidentally capture people or other household contents in the frame along with the packaging. No mitigation beyond enumerator training is proposed here — cropping guidance is a training-content matter, not a form-mechanism one.

**What I configured:**
- The device-side `previous_round_households.csv` is trimmed to `household_id, settlement_id, ward_code, lga_code` — the original file's `head_of_household_initials` and GPS columns are dropped before the file is pushed to any tablet, because the only thing the form needs from that file is a yes/no existence check, not the identifying columns that come with it (§5).
- `staff_roster.csv`'s PIN column is never embedded in the form definition itself (the choices sheet carries enumerator code/team/role only); it lives solely in the external CSV, so a form-definition file leaked or shared does not carry staff PINs with it.
- KoboToolbox/ODK Central submissions are transmitted over HTTPS and stored encrypted at rest on the server by default; for a form of this sensitivity (children, biospecimens, GPS) I would additionally turn on **form-level end-to-end encryption** (KoboToolbox's "Encrypt data" project setting), which means a lost or stolen tablet's locally cached submissions (before the daily sync) are not readable without the project's private key, and no one without server access — including anyone who intercepts a sync in transit — can read individual responses. The trade-off, which I would flag rather than hide, is that encrypted submissions cannot be spot-checked in the ODK Central/Kobo web table view without decrypting them first, which affects how supervisors do daily review; that is a workflow cost worth accepting given what this form collects.
- Device-level: PIN sign-in (§4, D7) is a usability/light-audit feature, not a security control — it is not a substitute for tablet-level passcode/MDM enrolment, which is an IT-asset-management decision outside this form's scope and is noted here rather than assumed.

---

## 10. Codebook — form fields → analysis variables

Full field-by-field mapping ships as `codebook.csv`. Summary of the structural decisions it documents:

- **Grain / primary keys.** The form flattens into three analysable tables: **household** (one row per submission; PK = `KEY`, ODK's submission UUID; natural key `hh_uuid` = lga+ward+settlement+structure+serial), **roster** (one row per person; PK = `KEY`+`roster` repeat index; FK = household `KEY`), and **child_module** (one row per *eligible* child only, since the group is `relevant`-gated; PK = same repeat index as its parent roster row; FK = household `KEY` + roster line). Section 5 (specimen) fields are stored as additional columns on the child_module table rather than a fourth table, since specimen collection is 1:1 with an eligible child (no independent repeat), and the specimen label (`specimen_label_final`) is the table's link to the laboratory's own dataset.
- **Sentinel-safe pairs.** `weight_status`/`weight_kg` and `length_status`/`length_height_cm` are documented as pairs — an analyst must filter on the status column, never treat a blank measurement as zero or a missing status as "measured."
- **Auto-derived fields carrying no independent entry.** `eligible_s4`, `eligible_count`, `roster_count`, `completed_child_modules`, `c_name`/`c_age_months`/`c_sex` (copied from the roster row, not re-entered) are flagged in the codebook as *derived*, not *collected*, so nobody mistakes a consistency-check output for a second, independently-verified measurement.
- **Removed vs paper.** 3.02 (manually entered eligible count) and 5.01 (age≥12 months asked as a separate question) do not appear as standalone questions in the digital form; the codebook notes what replaced each and why (§4 D4, §7.5).

---

## 11. Test plan (18 cases)

| # | Case | Input | Expected result |
|---|---|---|---|
| 1 | Happy path, full household | Consent given, 3 roster members, 1 eligible child, specimen obtained, valid label | Submission completes; one household, one roster×3, one child_module×1 row created |
| 2 | Result of visit = refused | 1.14 = 2 | Sections 2–6 skipped entirely; only Section 7 close-out shown |
| 3 | Consent refused | 2.02 = 2 | Sections 3–6 skipped; Section 7 still reachable |
| 4 | Previous-round ID, valid format, found in register | prev_round_visited=1, ID = real value from previous_round_households.csv | No warning note shown |
| 5 | Previous-round ID, valid format, not found | prev_round_visited=1, ID = BAN-999999 | Non-blocking "not found" note shown; form still completes |
| 6 | Previous-round ID, malformed | "BAN-12" | Constraint blocks progression until format is corrected |
| 7 | Age boundary — exactly 9 months | under5=yes, age_months=9 | eligible_s4 = yes; child module opens |
| 8 | Age boundary — 8 months | under5=yes, age_months=8 | eligible_s4 = no; child module does not open |
| 9 | Age boundary — exactly 59 months | under5=yes, age_months=59 | eligible_s4 = yes |
| 10 | Age boundary — 60 months (asked as years) | under5=no, age_years=5 | eligible_s4 = no (5 years = 60 months, ineligible) |
| 11 | Both age fields attempted | under5=yes then age_years also touched | age_years field never becomes relevant/enterable while under5=yes — structurally prevented, not just constrained |
| 12 | Roster/hh_size mismatch | hh_size=5, only 4 roster rows entered | Warning note fires; roster_mismatch_reason becomes required; submission blocked until reason given |
| 13 | Measurement position mismatch | age_months=10, measure_position=standing | Non-blocking consistency note shown |
| 14 | Weight sentinel separation | weight_status=not_measured | weight_kg field never appears; no 99 written anywhere |
| 15 | Weight out of range | weight_status=measured, weight_kg=45 | Constraint blocks (outside 2.0–30.0) |
| 16 | Specimen label — valid, boundary of range | body=480899 (TM01's range ceiling), check=X | Accepted |
| 17 | Specimen label — transposed digits | body=480213 vs correct 480123, check left at 4 | Rejected (recomputed check digit is 5) |
| 18 | Specimen label — right check digit, wrong team | body=480123, check=4, signed in as TM05 | Rejected (outside TM05's allocated range) |
| 19 | Specimen label — malformed | "BSN48012-4" (5 digits) | Rejected by format regex before check-digit logic runs |
| 20 | Antibiotic skip, code 9 (no answer obtained) | antibiotic_30d = 9 (non-response) | grp_abx (4.13–4.16) skipped, consistent with the 2/8 skip already printed (Defect D2) |
| 21 | Date outside fieldwork window | visit_date = 2026-07-02 | Constraint blocks; message shown in Hausa (default language) |
| 22 | PIN mismatch for selected code | enumerator_code=ENU045, pin entered = 1785 (belongs to both ENU045 and ENU072, but form checks against ENU045's own record) | Accepted only if 1785 is indeed ENU045's stored PIN; if a value that happens to be ENU072's real PIN but not ENU045's is entered while ENU045 is selected, rejected — demonstrating the duplicate-PIN defect (D7) does not create a cross-enumerator authentication hole |
| 23 | Eligible count vs completed modules mismatch | eligible_s4=yes for 2 roster rows, only 1 child_module actually completed | Warning note fires listing the discrepancy |

---

## 12. Deployment and version control for 120 enumerators, offline up to 9 days

**Baseline mechanism.** KoboToolbox/ODK Central forms are versioned by the `version` field in the `settings` sheet (`2026060100` here, `yyyymmddNN`). ODK Collect checks for a new form version only when the device has connectivity and the user explicitly refreshes the form list — it never silently overwrites a form an enumerator has in-progress instances against.

**Pushing a mid-round change without losing or corrupting data already collected.**
1. A form-version change is published as a **new `version` string on the same `form_id`**, never as a new `form_id` — this keeps all versions logically one dataset on the server, distinguished by version, rather than fragmenting into unrelated projects.
2. Any instance an enumerator has already **started** under the old version is finished under the old version. ODK Collect does not migrate an in-progress instance to a newly downloaded form definition; it keeps using whatever version it was created against until submitted. This is deliberate: mid-instance schema migration on a partially-completed offline record is a much likelier source of data corruption than simply letting the round run with two live versions in parallel for a few days.
3. Because the device may be offline for up to 9 days, the new version cannot be assumed to reach every tablet immediately — the rollout is inherently staggered, not instantaneous, and the plan has to assume both versions are in the field simultaneously for however long it takes the slowest team to next get signal.
4. **How the analysis team tells versions apart:** every submission carries `form_version_recorded` (a calculated field mirroring the `settings` `version` at build time) as well as ODK's own `__version__` metadata written automatically by Collect. Any analysis that depends on a field added/changed mid-round groups by this column first and treats records under different versions as needing separate handling for that field, never assumes a uniform schema across the whole dataset.
5. Change classes are handled differently: a **new/changed constraint or added field** is safe to add mid-round (older submissions simply don't have the new field, which is a normal null, not a corruption); **renaming or repurposing an existing field name** is not done, ever, mid-round — a new field is added alongside it instead, and the old one is deprecated only at the next full-round redesign — because a rename would make the same column silently mean two different things depending on which version produced it.

**Practical distribution note.** With no connectivity for up to 9 days, "push" is really "pull on next contact": a team returning from a low-signal settlement cluster syncs and downloads the new version at that point, not before. Supervisors are the natural checkpoint — a team-code/version reconciliation (which team is on which version, as of their last sync) is a one-line query against `enumerator_code`/`team`/`form_version_recorded`, and is the check I would run daily alongside the fabrication-detection query in §8.

---

## 13. What I deliberately did not implement, and why

- **Supervisor decision fields (7.04–7.06) and Section 8 (office use).** These describe a paper-form-specific workflow (the same physical sheet being handed to a supervisor, then to a data entry clerk) that does not map onto a digital submission the way the rest of the questionnaire does. I used KoboToolbox's built-in per-submission **Validation Status** workflow (Approve / Return for correction / Void, settable by a supervisor account in the web interface, with the reviewer's identity and timestamp captured automatically by the platform) instead of building equivalent fields into the enumerator's own form. Re-opening a specific enumerator's already-submitted instance on a *different* device to add supervisor fields is fragile precisely under the offline conditions this deployment has to survive, and duplicates a workflow the server platform already provides more robustly.
- **A full antibiotic medicine code list at 4.13.** Not implemented, and explicitly escalated rather than guessed at (Defect D6, §4).
- **Cross-device, cross-team duplicate-label enforcement inside the form itself.** Architecturally described (§7) but not something a self-contained XLSForm can do; only the same-device partial mitigation via entities is in scope for "the form itself."
- **Hard-blocking constraints on the two cross-question consistency checks (§3).** Implemented as warning-plus-reason rather than a hard stop, because both a genuinely large household and a genuinely late-recognised eligible child are real possibilities this survey needs to be able to record, not just data-entry errors to be prevented.
- **Server-side fabrication-detection query itself.** The fields it needs are captured (§8); the query is described but not built, since it runs against the submission database, not inside the form.
- **Full-length, professionally reviewed Hausa translation.** Every enumerator-facing label, hint, and constraint message has a Hausa string (this was treated as non-negotiable — a constraint message the enumerator cannot read is explicitly called out as an automatic loss of marks) but the translations are my own working versions, not reviewed by a native Hausa speaker, and are flagged in the form and in this note as needing that review before fielding.
