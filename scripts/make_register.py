import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "constraint_register"

cols = ["Q#", "Field name(s)", "Constraint / rule added", "What it prevents",
        "Source / justification", "Type"]
ws.append(cols)

rows = [
("1.06","structure_no","Integer, range 1-999","Non-numeric or absurd structure numbers entering the identifier chain used to link to the previous round","Judgement -- paper form gives 3 boxes, so 999 is the printable maximum","Range"),
("1.07","hh_serial_no","Integer, range 1-999","Same as above for the household serial","Judgement -- 3-box field","Range"),
("1.10","visit_date","Date within 2026-06-01 to 2026-06-30 inclusive","Dates outside the approved fieldwork window (mis-set tablet clocks, prior/future-dated forms)","Questionnaire header: 'Fieldwork period 1 to 30 June 2026'. NOTE: this contradicts the Operating Conditions statement that 'fieldwork runs 14 days' -- see Defect D1; the questionnaire's own printed text was used as the binding constraint since it is the ethics-approved artefact","Range + defect"),
("1.11","gps_entrance / gps_accuracy","Warning note (non-blocking) when parsed accuracy exceeds 30m","Silent acceptance of unusable GPS fixes without giving the enumerator a chance to recapture on open ground","Judgement -- 30m is a common consumer-GPS handheld accuracy threshold used in EPI/SIA microplanning; not blocking because forcing a hard stop when the device genuinely cannot get a better fix would strand the enumerator indoors with no escape route","Soft/warning"),
("1.12->1.13","prev_round_visited, prev_household_id","prev_household_id only relevant/required when prev_round_visited='1'","A previous-round ID being recorded for a household that was not in the previous round","Directly stated skip instruction ('2 or 8 -> 1.14')","Skip logic"),
("1.12->1.13 (gap)","prev_round_visited","Non-response code 9 (question asked, no answer obtained) is treated the same as 2/8 for the purposes of the skip -- 1.13 is not shown","The printed skip ('2 or 8 -> 1.14') is silent on code 9; without this the form would ask for a previous-round ID from a household whose prior-visit status is unknown","Judgement -- see Defect D2. Applied as a single global design rule (any non-affirmative/non-response answer skips forward) rather than a per-question patch, and documented once here","Gap-fill"),
("1.13","prev_household_id","Regex ^BAN-[0-9]{6}$","Free-text entry that cannot be matched against the previous-round register at all (wrong prefix, wrong digit count, stray characters)","Format shown on the paper form: 'BAN- ______________'; digit count taken from the previous_round_households.csv household_id column (BAN-000001 style)","Format"),
("1.13","prev_household_id","Soft note if pulldata() lookup against previous_round_households.csv returns nothing","An ID that does not exist in the frame going unnoticed until office data entry, when the household can no longer be revisited to correct it","Data pack: previous_round_households.csv supplied specifically to support this cross-check. Kept non-blocking because the register may itself be incomplete/have transcription variants; a hard block would stop fieldwork on a register defect, not a form-entry error","Cross-reference, soft"),
("1.14","result_of_visit","Sections 2-7 (interview, roster, environment) are relevant only when result_of_visit='1'; Section 7 close-out remains reachable in all cases","Enumerator continuing to interview after a refusal, vacant dwelling, or three failed visits, which the paper explicitly forbids ('do not complete any further section')","Directly stated skip instruction ('2, 3 or 4 -> END') and interviewer note","Skip logic"),
("2.02","consent_given","Sections 3-6 relevant only when consent_given='1'","Interview continuing after consent is refused","Directly stated skip instruction ('2 -> END')","Skip logic"),
("3.01","hh_size","Integer, range 1-30","Implausible household sizes (blank, zero, four-digit typo) entering the roster-count reconciliation","Judgement -- 30 is a generous outlier bound for this survey population; a household above it should be flagged to a supervisor rather than silently rejected","Range"),
("3 (roster)","under5, age_years, age_months","Mutually exclusive fields: age_years relevant/required only if under5='2'; age_months relevant/required only if under5='1'; ranges 5-97 and 0-59 respectively","Both age fields being filled, or neither, for the same person -- the paper form relies on the interviewer's judgement to leave the 'other' column blank, and nothing stops both being completed or both left empty. See Defect D3","Judgement, structural redesign of the two-column age field into an explicit switch + two constrained fields","Structural / range"),
("3 (roster) col 7","eligible_s4","Auto-calculated (age-in-months 9-59) instead of asked as a question","Column 7 being both 'office use, must be left blank in the field' (interviewer note) and something 3.02 asks the enumerator to read directly ('From column (7), how many...') -- a direct internal contradiction. See Defect D4","Resolved in the form by computing it, which is what a clerk was doing manually from the same source data (age) in the office -- no content was added, only automated","Structural / auto-calc"),
("3.02","eligible_count","Replaced by an automatic count of roster entries with eligible_s4='yes'; the question is not asked","Same contradiction as above; also removes a step where a manually-entered count could disagree with what the roster actually contains","See D4. This also functions as one of the two required cross-question consistency checks","Structural / consistency"),
("3.02 skip","child_module/specimen groups","relevant on eligible_s4='yes' (equivalent to the paper's '00 -> Section 6')","Section 4/5 content being asked for children who are not eligible","Directly stated skip + eligibility definition (9-59 completed months)","Skip logic"),
("Roster vs 3.01","roster_count, hh_size","Non-blocking note + required free-text reason field if count(roster) != hh_size","Household size and the roster silently disagreeing, which the paper leaves to an office clerk to notice after the fact","Explicit requirement: 'reconcile the stated household size against the roster'","Consistency check"),
("Section3/4 link","eligible_count, completed_child_modules","Non-blocking note if the two counts differ","Number of eligible children and number of completed child modules silently disagreeing (a child skipped, or a module opened for an ineligible line)","Explicit requirement: 'reconcile...the stated number of eligible children against the number of child modules completed'","Consistency check"),
("4.05","weight_status, weight_kg","weight_kg only relevant/required when weight_status='measured'; range 2.0-30.0 kg","Sentinel code 99 ('not measured') being entered into the same numeric field as a real measurement -- indistinguishable from a mistyped 9.9kg or 99.0kg. See Defect D5 / sentinel-collision handling","WHO Child Growth Standards plausible weight range for 9-59 months (approx. 2nd-99.9th centile with margin); sentinel separation is a data-management judgement","Sentinel separation + range"),
("4.06","length_status, length_height_cm","length_height_cm only relevant/required when length_status='measured'; range 45.0-140.0 cm","Same sentinel-collision problem as 4.05, for the 99 'not measured' code","WHO Child Growth Standards plausible length/height range for 9-59 months; sentinel separation is a data-management judgement","Sentinel separation + range"),
("4.07","measure_position vs c_age_months","Non-blocking note if position and age look inconsistent (standing <24m or recumbent >=24m)","A likely mis-selected measurement position going unflagged until analysis, when a +/-0.7cm WHO correction would otherwise need to be guessed at","WHO Multicentre Growth Reference Study convention (recumbent length <24m, standing height >=24m, with a stated correction only when protocol deviations occur)","Soft consistency check"),
("4.08->4.09/4.10","card_seen, measles_card, measles_recall","measles_card relevant only if card_seen='1'; measles_recall relevant only if card_seen='2'","Both a card-based and a recall-based measles question being asked of the same child, or neither","Directly stated skip ('2 -> 4.10'; 4.09 '-> 4.11')","Skip logic"),
("4.12->Section5","antibiotic_30d, grp_abx","grp_abx (4.13-4.16) relevant only when antibiotic_30d='1' (2, 8, and non-response all skip forward, same global rule as 1.12)","4.13-4.16 being asked when the paper's own skip says they should not be","Directly stated skip ('2 or 8 -> Section 5') plus the same non-response gap-fill described for 1.12","Skip logic + gap-fill"),
("4.13","antibiotic_code","Only choice available is 96 'Other, specify'; 4.14 required when selected","The medicine code list referenced by the question ('record from the medicine list') was not supplied anywhere in the data pack -- no controlled vocabulary exists to build the real choice list against. See Defect D6","Escalated, not resolved -- fabricating plausible-looking medicine codes would create false analytic precision. Implemented as an honest placeholder until a real list is issued","Escalated defect"),
("5.01","specimen group relevant","relevant on eligible_s4='yes' and age_months>=12, question itself not asked separately","5.01 duplicates information already captured at roster stage (age in months); asking it again creates a second, possibly contradictory, source of truth for the same fact","Judgement -- the age is already known from the roster, so deriving eligibility removes a place where the two could disagree","Structural / auto-calc"),
("5.03","specimen_label_scan/manual/final","Format regex ^BSN[0-9]{6}-[0-9X]$; check-digit recomputation (modulus 11, weights 2-7 right to left applied to the 6-digit body, remainder 10 -> 'X') must match the printed check character; body number must fall inside the range allocated to the signed-in team in specimen_label_allocation.csv","(a) mistyped/mis-scanned label numbers reaching the lab as if valid; (b) a label from another team's allocation being recorded against this team's child, which would misattribute the specimen at reconciliation","Check-digit scheme and range table: specimen_label_allocation.csv, column 'check_digit_scheme'. See test cases in the design note","Format + checksum + cross-reference"),
("5.03","specimen_label_scan","type=barcode (camera scan) offered ahead of manual entry","Transcription error on an 11-character alphanumeric code being copied by hand under field conditions","Judgement -- barcode capture eliminates the commonest source of check-digit failures (mis-keying) rather than only catching it after the fact","Design choice"),
("5.05","cold_box_temp_c","Range constraint -0.5 to 10.0 C (hard); non-blocking note if outside 2-8 C","Implausible thermometer readings (e.g. a misplaced decimal) entering the record; readings outside the safe cold-chain band being missed rather than flagged for immediate action","WHO EPI cold-chain guidance (2-8 C transport/storage band); -0.5/10.0 outer bound is a data-entry sanity bound, wider than the operational band so a genuine but concerning reading is not blocked, only flagged","Range + soft warning"),
("6.07","hh_assets","constraint: 'H' (None of these) cannot be selected together with any other option","A logically inconsistent asset record (owns a radio AND owns none of these)","Judgement -- standard select_multiple exclusivity pattern for a 'none of the above' option","Consistency check"),
("Auth (pre-1.01)","enumerator_pin","enumerator_pin must equal pulldata('staff_roster','pin','name',${enumerator_code}) for the code the enumerator selected","staff_roster.csv contains a duplicate PIN (1785, shared by ENU045 and ENU072) -- using PIN alone as the lookup key would let one enumerator's submissions be silently attributed to the other. See Defect D7 (data-pack defect, not questionnaire)","Discovered by inspecting staff_roster.csv; resolved by keying the lookup on the (unique) enumerator code and using the PIN only as a match/confirmation check against that specific code's record, never as the primary key","Data-pack defect fix"),
]

for r in rows:
    ws.append(list(r))

widths = [12, 22, 46, 46, 46, 16]
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w

for row in ws.iter_rows(min_row=1, max_row=1):
    for c in row:
        c.font = Font(bold=True, name="Arial", size=10, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="4472C4")
        c.alignment = Alignment(wrap_text=True, vertical="center")

for row in ws.iter_rows(min_row=2):
    for c in row:
        c.font = Font(name="Arial", size=10)
        c.alignment = Alignment(wrap_text=True, vertical="top")

ws.freeze_panes = "A2"
ws.row_dimensions[1].height = 30

wb.save("/home/claude/build/constraint_register.xlsx")
print("Register rows:", ws.max_row - 1)
