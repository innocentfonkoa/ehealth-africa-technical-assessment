#!/usr/bin/env python3
"""
Builds the HH2026 XLSForm (survey / choices / settings) for KoboToolbox.
Household Questionnaire HH2026v1 -> digital form.
"""
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill

wb = openpyxl.Workbook()

# ---------------------------------------------------------------------------
# SURVEY SHEET
# ---------------------------------------------------------------------------
ws_survey = wb.active
ws_survey.title = "survey"

SURVEY_COLS = [
    "type", "name", "label::English (en)", "label::Hausa (ha)",
    "hint::English (en)", "hint::Hausa (ha)",
    "appearance", "constraint",
    "constraint_message::English (en)", "constraint_message::Hausa (ha)",
    "relevant", "required", "required_message::English (en)",
    "default", "calculation", "repeat_count", "choice_filter", "read_only",
]
ws_survey.append(SURVEY_COLS)

# Convenience: row-adding helper. Pass a dict keyed by column name; blanks default to "".
def R(**kw):
    row = [kw.get(c, "") for c in SURVEY_COLS]
    ws_survey.append(row)

# NB: Hausa strings throughout are functional working translations produced for this
# exercise. They are flagged in the design note as requiring native-speaker review
# before fieldwork -- consistent with standard practice for translated survey instruments.

# ===========================================================================
# FORM METADATA / START
# ===========================================================================
R(type="start", name="start_ts")
R(type="end", name="end_ts")
R(type="today", name="today_date")
R(type="deviceid", name="device_id")
R(type="calculate", name="form_version_recorded", calculation="'HH2026v1.0'")

# ===========================================================================
# ENUMERATOR AUTHENTICATION (replaces free scroll through a 120-row list;
# PIN is entered, enumerator's own record is looked up and confirmed back
# to them). See constraint register / design note for the duplicate-PIN
# defect discovered in staff_roster.csv and how this design avoids it.
# ===========================================================================
R(type="begin_group", name="grp_auth", **{"label::English (en)": "Enumerator sign-in",
                                            "label::Hausa (ha)": "Shiga Mai Tambaya"})
R(type="select_one team_list", name="team", **{
    "label::English (en)": "Select your team code",
    "label::Hausa (ha)": "Zaɓi lambar ƙungiyar ku",
    "appearance": "minimal",
    "required": "yes",
})
R(type="select_one enumerator_list", name="enumerator_code", **{
    "label::English (en)": "Select your enumerator code",
    "label::Hausa (ha)": "Zaɓi lambar ku ta mai tambaya",
    "appearance": "minimal",
    "choice_filter": "team_code=${team}",
    "required": "yes",
})
R(type="text", name="enumerator_pin", **{
    "label::English (en)": "Enter your 4-digit PIN",
    "label::Hausa (ha)": "Shigar da lambar ku ta sirri (lamba 4)",
    "appearance": "numbers",
    "constraint": ". = pulldata('staff_roster','pin','name',${enumerator_code})",
    "constraint_message::English (en)": "PIN does not match the enumerator code selected. Ask your supervisor if you have forgotten your PIN.",
    "constraint_message::Hausa (ha)": "Lambar sirrin ba ta dace da lambar mai tambaya da aka zaɓa ba. Tambayi shugaban ku idan kun manta da lambar sirrin ku.",
    "required": "yes",
})
R(type="calculate", name="enumerator_role",
  calculation="pulldata('staff_roster','role','name',${enumerator_code})")
R(type="calculate", name="enumerator_assigned_lga",
  calculation="pulldata('staff_roster','assigned_lga','name',${enumerator_code})")
R(type="note", name="auth_confirm", **{
    "label::English (en)": "Signed in as ${enumerator_code}, team ${team}. If this is not you, restart the form.",
    "label::Hausa (ha)": "An shiga a matsayin ${enumerator_code}, ƙungiya ${team}. Idan wannan ba ku ba ne, sake fara fom ɗin.",
})
R(type="end_group", name="grp_auth_end")

STAGE1_MARKER = True
# ===========================================================================
# SECTION 1: HOUSEHOLD IDENTIFICATION
# ===========================================================================
R(type="begin_group", name="s1", **{"label::English (en)": "Section 1: Household identification",
                                      "label::Hausa (ha)": "Sashe na 1: Bayanan Gida"})

R(type="note", name="s1_note", **{"label::English (en)": "State: BANSARA",
                                    "label::Hausa (ha)": "Jiha: BANSARA"})
R(type="calculate", name="state", calculation="'BAN'")

R(type="select_one lga_list", name="lga", **{
    "label::English (en)": "1.02 Local Government Area",
    "label::Hausa (ha)": "1.02 Karamar Hukuma",
    "appearance": "minimal", "required": "yes"})

R(type="select_one ward_list", name="ward", **{
    "label::English (en)": "1.03 Ward",
    "label::Hausa (ha)": "1.03 Unguwa (Ward)",
    "appearance": "minimal", "choice_filter": "lga_code=${lga}", "required": "yes"})

# Settlement: 2,524 rows -> served via external CSV, NOT a choices-sheet list.
# Uses 'minimal autocomplete' (type-to-filter). NOTE: an earlier version used
# search('settlements','matches','ward_code',${ward}) to cascade on ward, but
# this failed on real KoboToolbox deployment: "Question 'settlement' is a
# select from file type, using 'search()'. This combination is not supported."
# Current KoboToolbox has deprecated search() for select_one_from_file (its
# own docs no longer mention it). Fixed here; see design response for detail.
# See design note "Serving the settlement list on a 2GB device".
R(type="select_one_from_file settlements.csv", name="settlement", **{
    "label::English (en)": "1.04 Settlement (type to search)",
    "label::Hausa (ha)": "1.04 Ƙauye/Sasari (rubuta don nema)",
    "appearance": "minimal autocomplete",
    "required": "yes"})

R(type="select_one yes_no", name="settlement_local_name_diff", **{
    "label::English (en)": "1.05 Is the settlement known locally by a different name?",
    "label::Hausa (ha)": "1.05 Shin an san wurin da wani suna daban a gida?",
    "appearance": "minimal"})
R(type="text", name="settlement_local_name", **{
    "label::English (en)": "Local name used",
    "label::Hausa (ha)": "Sunan da ake amfani da shi a gida",
    "relevant": "${settlement_local_name_diff}='1'",
    "required": "${settlement_local_name_diff}='1'"})

R(type="integer", name="structure_no", **{
    "label::English (en)": "1.06 Structure number painted on the dwelling",
    "label::Hausa (ha)": "1.06 Lambar gini da aka zana a gidan",
    "constraint": ". >= 1 and . <= 999",
    "constraint_message::English (en)": "Enter a structure number between 1 and 999.",
    "constraint_message::Hausa (ha)": "Shigar da lambar gini tsakanin 1 zuwa 999.",
    "required": "yes"})

R(type="integer", name="hh_serial_no", **{
    "label::English (en)": "1.07 Household serial number within the settlement",
    "label::Hausa (ha)": "1.07 Lambar jere ta gidan a cikin ƙauyen",
    "constraint": ". >= 1 and . <= 999",
    "constraint_message::English (en)": "Enter a serial number between 1 and 999.",
    "constraint_message::Hausa (ha)": "Shigar da lambar jere tsakanin 1 zuwa 999.",
    "required": "yes"})

R(type="calculate", name="hh_uuid",
  calculation="concat(${lga},'-',${ward},'-',${settlement},'-',${structure_no},'-',${hh_serial_no})")

R(type="calculate", name="enu_code_final", calculation="${enumerator_code}")
R(type="calculate", name="team_final", calculation="${team}")

R(type="date", name="visit_date", **{
    "label::English (en)": "1.10 Date of visit",
    "label::Hausa (ha)": "1.10 Ranar ziyara",
    "constraint": ". >= date('2026-06-01') and . <= date('2026-06-30')",
    "constraint_message::English (en)": "Date must be within the fieldwork period, 1-30 June 2026.",
    "constraint_message::Hausa (ha)": "Ranar dole ta kasance a cikin lokacin aikin filin, 1-30 Yuni 2026.",
    "default": "today()",
    "required": "yes"})

R(type="geopoint", name="gps_entrance", **{
    "label::English (en)": "1.11 GPS reading at the entrance to the dwelling",
    "label::Hausa (ha)": "1.11 Matsayin GPS a ƙofar gidan",
    "required": "yes"})
R(type="calculate", name="gps_accuracy",
  calculation="number(substring-after(substring-after(substring-after(${gps_entrance},' '),' '),' '))")
R(type="note", name="gps_accuracy_warn", **{
    "label::English (en)": "Recorded GPS accuracy is poor (over 30m). Move to open ground and recapture if possible: ${gps_accuracy} m.",
    "label::Hausa (ha)": "Daidaiton GPS da aka rubuta bai yi kyau ba (fiye da mita 30). Idan zai yiwu, matsa zuwa buɗaɗɗen wuri a sake ɗauka: ${gps_accuracy} m.",
    "relevant": "${gps_accuracy} > 30"})

R(type="select_one yes_no_dk", name="prev_round_visited", **{
    "label::English (en)": "1.12 Was this household visited during the October 2025 round?",
    "label::Hausa (ha)": "1.12 Shin an ziyarci wannan gidan a lokacin zagayen Oktoba 2025?",
    "appearance": "minimal", "required": "yes"})

R(type="text", name="prev_household_id", **{
    "label::English (en)": "1.13 Household identifier from the October 2025 round (format BAN-######)",
    "label::Hausa (ha)": "1.13 Lambar gida daga zagayen Oktoba 2025 (tsari BAN-######)",
    "relevant": "${prev_round_visited}='1'",
    "constraint": "regex(.,'^BAN-[0-9]{6}$')",
    "constraint_message::English (en)": "Format must be BAN- followed by 6 digits, e.g. BAN-000123.",
    "constraint_message::Hausa (ha)": "Tsari dole ya zama BAN- sannan lambobi 6, misali BAN-000123.",
    "required": "${prev_round_visited}='1'"})
R(type="calculate", name="prev_household_match",
  calculation="pulldata('previous_round_households','settlement_id','household_id',${prev_household_id})")
R(type="note", name="prev_household_not_found", **{
    "label::English (en)": "This ID was not found in the previous-round register. Please check it against the paper listing and correct if needed; if it is confirmed correct, continue.",
    "label::Hausa (ha)": "Ba a sami wannan lambar a cikin rajistar zagaye na baya ba. Da fatan za a duba jerin takarda a gyara idan ya cancanta; idan an tabbatar daidai ne, ci gaba.",
    "relevant": "${prev_round_visited}='1' and string-length(${prev_household_id})=10 and string-length(${prev_household_match})=0"})

R(type="select_one visit_result", name="result_of_visit", **{
    "label::English (en)": "1.14 Result of visit",
    "label::Hausa (ha)": "1.14 Sakamakon ziyara",
    "appearance": "minimal", "required": "yes"})

R(type="end_group", name="s1_end")

STAGE2_MARKER = True

# ===========================================================================
# SECTION 2: CONSENT
# ===========================================================================
R(type="begin_group", name="s2", relevant="${result_of_visit}='1'",
  **{"label::English (en)": "Section 2: Consent", "label::Hausa (ha)": "Sashe na 2: Yarda"})

R(type="select_one yes_no", name="consent_read", **{
    "label::English (en)": "2.01 Consent statement read aloud to the respondent in full?",
    "label::Hausa (ha)": "2.01 An karanta bayanin yarda a fili ga wanda ake tambaya, gaba ɗaya?",
    "appearance": "minimal", "required": "yes"})

R(type="select_one consent_result", name="consent_given", **{
    "label::English (en)": "2.02 Does the respondent consent to the household interview?",
    "label::Hausa (ha)": "2.02 Shin wanda ake tambaya ya yarda da tambayoyin gidan?",
    "appearance": "minimal", "required": "yes"})

R(type="select_one relationship_list", name="respondent_relationship", relevant="${consent_given}='1'",
  **{"label::English (en)": "2.03 Relationship of the respondent to the head of household",
     "label::Hausa (ha)": "2.03 Alaƙar wanda ake tambaya da shugaban gidan",
     "appearance": "minimal", "required": "${consent_given}='1'"})

R(type="end_group", name="s2_end")

# ===========================================================================
# SECTION 3: HOUSEHOLD ROSTER (repeat) + nested SECTION 4/5 per eligible child
# ===========================================================================
R(type="begin_group", name="s3", relevant="${result_of_visit}='1' and ${consent_given}='1'",
  **{"label::English (en)": "Section 3: Household roster", "label::Hausa (ha)": "Sashe na 3: Jerin Mutane"})

R(type="integer", name="hh_size", **{
    "label::English (en)": "3.01 How many people usually live in this household?",
    "label::Hausa (ha)": "3.01 Mutane nawa ne suke zaune a wannan gidan a al'ada?",
    "constraint": ". >= 1 and . <= 30",
    "constraint_message::English (en)": "Enter a household size between 1 and 30. If genuinely larger, flag to your supervisor.",
    "constraint_message::Hausa (ha)": "Shigar da girman gida tsakanin 1 zuwa 30. Idan ya fi girma da gaske, sanar da shugaban ku.",
    "required": "yes"})

R(type="begin_repeat", name="roster", **{
    "label::English (en)": "Household member",
    "label::Hausa (ha)": "Memba na gida"})

R(type="calculate", name="line_no", calculation="position(..)")
R(type="text", name="member_name", **{
    "label::English (en)": "(2) Name or initials",
    "label::Hausa (ha)": "(2) Suna ko gajerun haruffa",
    "required": "yes"})
R(type="select_one relationship_list", name="relationship_head", **{
    "label::English (en)": "(3) Relationship to head",
    "label::Hausa (ha)": "(3) Alaƙa da shugaban gida",
    "appearance": "minimal", "required": "yes"})
R(type="select_one sex_list", name="sex", **{
    "label::English (en)": "(4) Sex",
    "label::Hausa (ha)": "(4) Jinsi",
    "appearance": "minimal", "required": "yes"})

R(type="select_one yes_no", name="under5", **{
    "label::English (en)": "Is this person under 5 years old?",
    "label::Hausa (ha)": "Wannan mutumin ba shekara 5 ba ne har yanzu?",
    "appearance": "minimal", "required": "yes",
    "hint::English (en)": "Determines whether age is captured in months (5) or years (6), matching the paper form's column design.",
    "hint::Hausa (ha)": "Yana tantance ko za a rubuta shekaru a watanni ko shekaru."})

R(type="integer", name="age_years", relevant="${under5}='2'", **{
    "label::English (en)": "(5) Age in completed years",
    "label::Hausa (ha)": "(5) Shekaru cikakku",
    "constraint": ". >= 5 and . <= 97",
    "constraint_message::English (en)": "Enter age in completed years, 5-97. Use code 98 only if truly unknown.",
    "constraint_message::Hausa (ha)": "Shigar da shekaru cikakku, 5-97.",
    "required": "${under5}='2'"})
R(type="integer", name="age_months", relevant="${under5}='1'", **{
    "label::English (en)": "(6) Age in completed months (under 5 only)",
    "label::Hausa (ha)": "(6) Watanni cikakku (ƙasa da shekara 5 kawai)",
    "constraint": ". >= 0 and . <= 59",
    "constraint_message::English (en)": "Enter age in completed months, 0-59.",
    "constraint_message::Hausa (ha)": "Shigar da watanni cikakku, 0-59.",
    "required": "${under5}='1'"})

# (7) Eligible for Section 4 -- on paper this is "office use... must be left blank in the
# field", yet 3.02 asks the enumerator to read it in the field. That internal contradiction
# is resolved here by computing it automatically; see design note "Defects found".
R(type="calculate", name="eligible_s4",
  calculation="if(${under5}='1' and number(${age_months})>=9 and number(${age_months})<=59,'yes','no')")

# ---- nested Section 4: child module (relevant only for eligible children) ----
R(type="begin_group", name="child_module", relevant="${eligible_s4}='yes'",
  **{"label::English (en)": "Section 4: Child module", "label::Hausa (ha)": "Sashe na 4: Bayanan Yaro"})

R(type="calculate", name="c_line", calculation="${line_no}")
R(type="calculate", name="c_name", calculation="${member_name}")
R(type="calculate", name="c_age_months", calculation="${age_months}")
R(type="calculate", name="c_sex", calculation="${sex}")

R(type="decimal", name="weight_status_note", calculation="")
ws_survey.delete_rows(ws_survey.max_row)  # discard placeholder row above

R(type="select_one measure_status", name="weight_status", **{
    "label::English (en)": "4.05 Weight measurement status",
    "label::Hausa (ha)": "4.05 Matsayin auna nauyi",
    "appearance": "minimal", "required": "yes"})
R(type="decimal", name="weight_kg", relevant="${weight_status}='measured'", **{
    "label::English (en)": "Weight of the child (kg)",
    "label::Hausa (ha)": "Nauyin yaro (kg)",
    "constraint": ". >= 2.0 and . <= 30.0",
    "constraint_message::English (en)": "Weight must be between 2.0 and 30.0 kg (WHO child growth standards plausible range, 9-59 months).",
    "constraint_message::Hausa (ha)": "Nauyi dole ya kasance tsakanin 2.0 zuwa 30.0 kg.",
    "required": "${weight_status}='measured'"})

R(type="select_one measure_status", name="length_status", **{
    "label::English (en)": "4.06 Length/height measurement status",
    "label::Hausa (ha)": "4.06 Matsayin auna tsawo",
    "appearance": "minimal", "required": "yes"})
R(type="decimal", name="length_height_cm", relevant="${length_status}='measured'", **{
    "label::English (en)": "Length or height of the child (cm)",
    "label::Hausa (ha)": "Tsawon yaro (cm)",
    "constraint": ". >= 45.0 and . <= 140.0",
    "constraint_message::English (en)": "Length/height must be between 45.0 and 140.0 cm (WHO plausible range, 9-59 months).",
    "constraint_message::Hausa (ha)": "Tsawo dole ya kasance tsakanin 45.0 zuwa 140.0 cm.",
    "required": "${length_status}='measured'"})

R(type="select_one measure_position", name="measure_position", relevant="${length_status}='measured'", **{
    "label::English (en)": "4.07 Position in which the child was measured",
    "label::Hausa (ha)": "4.07 Matsayin da aka auna yaro",
    "appearance": "minimal", "required": "${length_status}='measured'"})
R(type="note", name="position_age_flag", **{
    "label::English (en)": "Check: children under 24 months are usually measured recumbent (lying); 24 months and over, standing. Confirm this is correct before continuing.",
    "label::Hausa (ha)": "Bincika: yara ƙasa da watanni 24 galibi ana aunawa a kwance; 24 zuwa sama, a tsaye. Tabbatar wannan daidai ne kafin ci gaba.",
    "relevant": "${length_status}='measured' and ((number(${c_age_months})<24 and ${measure_position}='standing') or (number(${c_age_months})>=24 and ${measure_position}='recumbent'))"})

R(type="select_one yes_no", name="card_seen", **{
    "label::English (en)": "4.08 May I see the child's vaccination card or health record?",
    "label::Hausa (ha)": "4.08 Zan iya ganin katin allurar yaro ko rikodin lafiya?",
    "appearance": "minimal", "required": "yes"})
R(type="select_one yes_no", name="measles_card", relevant="${card_seen}='1'", **{
    "label::English (en)": "4.09 Copy from the card: is a measles dose recorded?",
    "label::Hausa (ha)": "4.09 Kwafi daga kati: an rubuta allurar kyanda?",
    "appearance": "minimal", "required": "${card_seen}='1'"})
R(type="select_one yes_no_dk", name="measles_recall", relevant="${card_seen}='2'", **{
    "label::English (en)": "4.10 Has this child ever received a measles vaccination?",
    "label::Hausa (ha)": "4.10 Yaron ya taɓa samun allurar kyanda?",
    "appearance": "minimal", "required": "${card_seen}='2'"})

R(type="select_one yes_no_dk", name="diarrhoea_14d", **{
    "label::English (en)": "4.11 Has this child had diarrhoea in the past 14 days?",
    "label::Hausa (ha)": "4.11 Yaron ya sha zawo cikin kwanaki 14 da suka gabata?",
    "appearance": "minimal", "required": "yes"})

R(type="select_one yes_no_dk", name="antibiotic_30d", **{
    "label::English (en)": "4.12 Has this child taken any antibiotic medicine in the past 30 days?",
    "label::Hausa (ha)": "4.12 Yaron ya sha wani magani na rigakafin ƙwayoyin cuta cikin kwanaki 30 da suka gabata?",
    "appearance": "minimal", "required": "yes"})

R(type="begin_group", name="grp_abx", relevant="${antibiotic_30d}='1'",
  **{"label::English (en)": "Antibiotic detail", "label::Hausa (ha)": "Bayani game da magani"})

R(type="select_one antibiotic_list", name="antibiotic_code", **{
    "label::English (en)": "4.13 Which antibiotic was taken? (see medicine list)",
    "label::Hausa (ha)": "4.13 Wane magani aka sha? (duba jerin magunguna)",
    "appearance": "minimal", "required": "yes",
    "hint::English (en)": "No controlled medicine-name code list was supplied in the data pack; only an 'Other, specify' option is implemented pending that list. See design note.",
    "hint::Hausa (ha)": "Ba a samar da cikakken jerin sunayen magunguna ba tukuna."})
R(type="text", name="antibiotic_other", relevant="${antibiotic_code}='96'", **{
    "label::English (en)": "4.14 If code 96, write the name of the medicine as reported.",
    "label::Hausa (ha)": "4.14 Idan lamba 96, rubuta sunan maganin kamar yadda aka ruwaito.",
    "required": "${antibiotic_code}='96'"})
R(type="select_one yes_no_dk", name="no_prescription", **{
    "label::English (en)": "4.15 Was the medicine obtained without a prescription from a health worker?",
    "label::Hausa (ha)": "4.15 An samu maganin ba tare da takardar likita daga ma'aikacin lafiya ba?",
    "appearance": "minimal", "required": "yes"})
R(type="select_one photo_result", name="photo_taken", **{
    "label::English (en)": "4.16 Was a photograph of the medicine packaging taken?",
    "label::Hausa (ha)": "4.16 An ɗauki hoton fakitin maganin?",
    "appearance": "minimal", "required": "yes"})
R(type="image", name="medicine_photo", relevant="${photo_taken}='1'", **{
    "label::English (en)": "Attach the photograph",
    "label::Hausa (ha)": "Haɗa hoton",
    "required": "${photo_taken}='1'"})

R(type="end_group", name="grp_abx_end")
R(type="end_group", name="child_module_end")

# ---- nested Section 5: specimen collection (relevant on eligibility + age>=12m) ----
R(type="begin_group", name="specimen", relevant="${eligible_s4}='yes' and number(${age_months})>=12",
  **{"label::English (en)": "Section 5: Specimen collection", "label::Hausa (ha)": "Sashe na 5: Tattara Samfurin"})

R(type="select_one yes_no", name="specimen_obtained", **{
    "label::English (en)": "5.02 Was a stool specimen obtained from this child?",
    "label::Hausa (ha)": "5.02 An samu samfurin taƙin yaro?",
    "appearance": "minimal", "required": "yes"})

R(type="begin_group", name="grp_label", relevant="${specimen_obtained}='1'",
  **{"label::English (en)": "Specimen label", "label::Hausa (ha)": "Lambar Samfurin"})

R(type="barcode", name="specimen_label_scan", **{
    "label::English (en)": "5.03 Scan the specimen label (or enter manually below if the scanner fails)",
    "label::Hausa (ha)": "5.03 Karanta lambar samfurin (ko shigar da hannu idan na'urar ba ta aiki)"})
R(type="text", name="specimen_label_manual", **{
    "label::English (en)": "If scanned above, leave blank. Otherwise enter the full label number, format BSN######-C",
    "label::Hausa (ha)": "Idan an karanta a sama, ka bar wofi. In ba haka ba, shigar da cikakken lambar, tsari BSN######-C",
    "required": "false()"})
R(type="calculate", name="specimen_label_raw",
  calculation="if(string-length(${specimen_label_scan})>0, ${specimen_label_scan}, ${specimen_label_manual})")
R(type="note", name="label_required_prompt", **{
    "label::English (en)": "A specimen label is required.",
    "label::Hausa (ha)": "Ana buƙatar lambar samfurin.",
    "relevant": "string-length(${specimen_label_raw})=0"})

R(type="calculate", name="label_format_ok",
  calculation="if(regex(${specimen_label_raw},'^BSN[0-9]{6}-[0-9X]$'),'1','0')")
R(type="calculate", name="label_body",
  calculation="substr(${specimen_label_raw},3,9)")
R(type="calculate", name="label_check_given",
  calculation="substr(${specimen_label_raw},10,11)")
# Modulus-11 check digit, weights 2..7 applied right to left across the 6-digit body.
R(type="calculate", name="label_d1", calculation="number(substr(${label_body},0,1))")
R(type="calculate", name="label_d2", calculation="number(substr(${label_body},1,2))")
R(type="calculate", name="label_d3", calculation="number(substr(${label_body},2,3))")
R(type="calculate", name="label_d4", calculation="number(substr(${label_body},3,4))")
R(type="calculate", name="label_d5", calculation="number(substr(${label_body},4,5))")
R(type="calculate", name="label_d6", calculation="number(substr(${label_body},5,6))")
R(type="calculate", name="label_sum",
  calculation="(${label_d1}*7)+(${label_d2}*6)+(${label_d3}*5)+(${label_d4}*4)+(${label_d5}*3)+(${label_d6}*2)")
R(type="calculate", name="label_remainder", calculation="${label_sum} mod 11")
R(type="calculate", name="label_check_expected",
  calculation="if(${label_remainder}=10,'X',string(${label_remainder}))")
R(type="calculate", name="label_check_ok",
  calculation="if(${label_check_given}=${label_check_expected},'1','0')")

# Range allocation: body number must fall inside the range allocated to this team.
R(type="calculate", name="label_prefix_expected",
  calculation="pulldata('specimen_label_allocation','label_prefix','team_code',${team})")
R(type="calculate", name="label_range_start",
  calculation="pulldata('specimen_label_allocation','range_start','team_code',${team})")
R(type="calculate", name="label_range_end",
  calculation="pulldata('specimen_label_allocation','range_end','team_code',${team})")
R(type="calculate", name="label_range_ok",
  calculation="if(number(${label_body})>=number(${label_range_start}) and number(${label_body})<=number(${label_range_end}),'1','0')")

R(type="text", name="specimen_label_final", relevant="${specimen_obtained}='1'", **{
    "label::English (en)": "Confirmed specimen label",
    "label::Hausa (ha)": "Lambar samfurin da aka tabbatar",
    "calculation": "${specimen_label_raw}",
    "constraint": "${label_format_ok}='1' and ${label_check_ok}='1' and ${label_range_ok}='1'",
    "constraint_message::English (en)": "Label rejected: check format BSN######-C, the check digit, and that the label belongs to your team's allocated range.",
    "constraint_message::Hausa (ha)": "An ƙi lambar: duba tsarin BSN######-C, lambar bincike, da ko lambar ta cikin jerin da aka ba ƙungiyar ku.",
    "read_only": "yes",
    "required": "${specimen_obtained}='1'",
    "hint::English (en)": "This box fills in automatically from the scan/entry above. If it stays blank after scanning, the label failed a check -- rescan or re-key it.",
    "hint::Hausa (ha)": "Wannan akwati yana cika kansa daga bincike/shigarwa a sama. Idan ya kasance babu komai bayan bincike, lambar ta kasa bincike -- sake bincika ko sake shigarwa."})

R(type="end_group", name="grp_label_end")

R(type="time", name="specimen_cold_time", relevant="${specimen_obtained}='1'", **{
    "label::English (en)": "5.04 Time the specimen was placed in the cold box",
    "label::Hausa (ha)": "5.04 Lokacin da aka sanya samfurin a cikin akwatin sanyi",
    "required": "${specimen_obtained}='1'"})
R(type="decimal", name="cold_box_temp_c", relevant="${specimen_obtained}='1'", **{
    "label::English (en)": "5.05 Temperature shown on the cold box thermometer at that time",
    "label::Hausa (ha)": "5.05 Zafin da aka gani a ma'aunin zafin akwatin sanyi",
    "constraint": ". >= -0.5 and . <= 10.0",
    "constraint_message::English (en)": "Temperature outside the plausible cold-chain range (-0.5 to 10.0 C). Recheck the thermometer reading.",
    "constraint_message::Hausa (ha)": "Zafi ya wuce iyakar da ake tsammani (-0.5 zuwa 10.0 C). Sake duba ma'aunin zafi.",
    "required": "${specimen_obtained}='1'"})
R(type="note", name="cold_chain_warn", **{
    "label::English (en)": "Temperature is outside the WHO EPI cold-chain range of 2-8 C for stool transport. Flag to your supervisor.",
    "label::Hausa (ha)": "Zafi ya wuce iyakar sarkar sanyi ta WHO (2-8 C). Sanar da shugaban ku.",
    "relevant": "${specimen_obtained}='1' and (number(${cold_box_temp_c})<2 or number(${cold_box_temp_c})>8)"})

R(type="select_one no_specimen_reason", name="no_specimen_reason", relevant="${specimen_obtained}='2'", **{
    "label::English (en)": "5.06 Reason no specimen was obtained",
    "label::Hausa (ha)": "5.06 Dalilin da ba a samu samfurin ba",
    "appearance": "minimal", "required": "${specimen_obtained}='2'"})
R(type="text", name="no_specimen_other", relevant="${no_specimen_reason}='96'", **{
    "label::English (en)": "5.07 If code 96, specify.",
    "label::Hausa (ha)": "5.07 Idan lamba 96, ƙayyade.",
    "required": "${no_specimen_reason}='96'"})

R(type="end_group", name="specimen_end")
R(type="end_repeat", name="roster_end")

R(type="calculate", name="roster_count", calculation="count(${roster})")
R(type="note", name="roster_mismatch_warn", **{
    "label::English (en)": "The number of people listed (${roster_count}) does not match the stated household size (${hh_size}). Recheck before continuing.",
    "label::Hausa (ha)": "Adadin mutanen da aka jera (${roster_count}) bai dace da girman gidan da aka faɗa ba (${hh_size}). Sake dubawa kafin ci gaba.",
    "relevant": "${roster_count}!=${hh_size}"})
R(type="text", name="roster_mismatch_reason", relevant="${roster_count}!=${hh_size}", **{
    "label::English (en)": "Reason for the mismatch between household size and roster count",
    "label::Hausa (ha)": "Dalilin rashin daidaito tsakanin girman gida da adadin jerin",
    "required": "${roster_count}!=${hh_size}"})

R(type="calculate", name="eligible_count",
  calculation="count(${roster}[./child_module/eligible_s4_dup='yes'])")
ws_survey.delete_rows(ws_survey.max_row)  # this predicate style is not valid across groups; replaced below
R(type="calculate", name="eligible_count",
  calculation="count(${roster}[eligible_s4='yes'])")
R(type="calculate", name="completed_child_modules",
  calculation="count(${roster}[eligible_s4='yes'][string-length(child_module/c_name)>0])")
R(type="note", name="eligible_vs_completed_warn", **{
    "label::English (en)": "Number of eligible children (${eligible_count}) does not match the number of completed child modules (${completed_child_modules}). Check before closing the form.",
    "label::Hausa (ha)": "Adadin yaran da suka cancanta (${eligible_count}) bai dace da adadin sassan yara da aka cika ba (${completed_child_modules}). Duba kafin rufe fom ɗin.",
    "relevant": "${eligible_count}!=${completed_child_modules}"})

R(type="end_group", name="s3_end")

# ===========================================================================
# SECTION 6: HOUSEHOLD ENVIRONMENT
# ===========================================================================
R(type="begin_group", name="s6", relevant="${result_of_visit}='1' and ${consent_given}='1'",
  **{"label::English (en)": "Section 6: Household environment", "label::Hausa (ha)": "Sashe na 6: Muhallin Gida"})

R(type="select_one water_source_list", name="water_source", **{
    "label::English (en)": "6.01 What is the main source of drinking water for members of this household?",
    "label::Hausa (ha)": "6.01 Mene ne babban tushen ruwan sha na membobin wannan gidan?",
    "appearance": "minimal", "required": "yes"})
R(type="select_one toilet_list", name="toilet_facility", **{
    "label::English (en)": "6.02 What kind of toilet facility do members of this household usually use?",
    "label::Hausa (ha)": "6.02 Wace irin bayan gida membobin wannan gidan suke amfani da ita a al'ada?",
    "appearance": "minimal", "required": "yes"})
R(type="select_one yes_no", name="keeps_animals", **{
    "label::English (en)": "6.03 Does this household keep poultry or livestock inside the compound?",
    "label::Hausa (ha)": "6.03 Wannan gidan yana kiwon kaji ko dabbobi a cikin gidan?",
    "appearance": "minimal", "required": "yes"})
R(type="select_one yes_no_dk", name="animal_antibiotics", relevant="${keeps_animals}='1'", **{
    "label::English (en)": "6.04 Have any antibiotic medicines been given to these animals in the past 12 months?",
    "label::Hausa (ha)": "6.04 An ba dabbobin nan wani magani na rigakafin ƙwayoyin cuta a cikin watanni 12 da suka gabata?",
    "appearance": "minimal", "required": "${keeps_animals}='1'"})
R(type="select_one handwashing_list", name="handwashing", **{
    "label::English (en)": "6.05 Observe: is there a handwashing station with both soap and water available?",
    "label::Hausa (ha)": "6.05 Kalla: akwai wurin wanke hannu da sabulu da ruwa duka biyu?",
    "appearance": "minimal", "required": "yes"})
R(type="select_one yes_no_dk", name="hh_diarrhoea_2w", **{
    "label::English (en)": "6.06 Has any member of this household had diarrhoea in the past two weeks?",
    "label::Hausa (ha)": "6.06 Wani mamba a gidan ya sha zawo cikin makonni biyu da suka gabata?",
    "appearance": "minimal", "required": "yes"})
R(type="select_multiple assets_list", name="hh_assets", **{
    "label::English (en)": "6.07 Which of the following does this household own? Select all that apply.",
    "label::Hausa (ha)": "6.07 Wanne daga cikin waɗannan wannan gidan yake da su? Zaɓi duka da suka dace.",
    "appearance": "minimal",
    "constraint": "not(selected(.,'H') and count-selected(.)>1)",
    "constraint_message::English (en)": "'None of these' cannot be selected together with other items.",
    "constraint_message::Hausa (ha)": "Ba za a iya zaɓar 'Babu ɗayansu' tare da wasu abubuwa ba.",
    "required": "yes"})

R(type="end_group", name="s6_end")

# ===========================================================================
# SECTION 7: CLOSE-OUT (enumerator-facing only; supervisor review and office
# use are handled outside this form -- see design note "Scope decisions").
# ===========================================================================
R(type="begin_group", name="s7", **{"label::English (en)": "Section 7: Close-out",
                                      "label::Hausa (ha)": "Sashe na 7: Kammalawa"})

R(type="time", name="interview_end_time", **{
    "label::English (en)": "7.01 Time the interview ended",
    "label::Hausa (ha)": "7.01 Lokacin da tambayoyin suka ƙare",
    "hint::English (en)": "Enter the current time now.",
    "hint::Hausa (ha)": "Shigar da lokacin yanzu.",
    "required": "yes"})
R(type="text", name="office_observation", **{
    "label::English (en)": "7.02 Record any observation that may help the office interpret this form.",
    "label::Hausa (ha)": "7.02 Rubuta duk wata lura da za ta taimaka wa ofis fahimtar wannan fom.",
    "appearance": "multiline"})
R(type="note", name="signature_note", **{
    "label::English (en)": "7.03 Enumerator identity and timestamp are recorded automatically (${enumerator_code}, ${end_ts}) in place of a physical signature.",
    "label::Hausa (ha)": "7.03 Ana rikodin sunan mai tambaya da lokaci ta atomatik (${enumerator_code}, ${end_ts}) maimakon sa hannu na jiki."})

R(type="end_group", name="s7_end")

# ---------------------------------------------------------------------------
# CHOICES SHEET
# ---------------------------------------------------------------------------
ws_ch = wb.create_sheet("choices")
CH_COLS = ["list_name", "name", "label::English (en)", "label::Hausa (ha)", "lga_code", "team_code"]
ws_ch.append(CH_COLS)

def C(list_name, name, en, ha="", lga_code="", team_code=""):
    ws_ch.append([list_name, name, en, ha, lga_code, team_code])

import csv as _csv

# lga_list (4 rows, embedded - trivially small)
with open("/mnt/user-data/uploads/lgas.csv") as f:
    for row in _csv.DictReader(f):
        C("lga_list", row["name"], row["label"], row["label"])

# ward_list (40 rows, embedded with lga_code filter column - trivially small)
with open("/mnt/user-data/uploads/wards.csv") as f:
    for row in _csv.DictReader(f):
        C("ward_list", row["name"], row["label"], row["label"], lga_code=row["lga_code"])

# team_list (24 teams)
for i in range(1, 25):
    C("team_list", f"TM{i:02d}", f"Team {i:02d}", f"Ƙungiya {i:02d}")

# enumerator_list (120 rows - small enough to embed; PIN itself is NOT put in choices,
# it stays only in the external staff_roster.csv used via pulldata(), so it never
# appears inside the form definition XML that every device carries. See design note.)
with open("/mnt/user-data/uploads/staff_roster.csv") as f:
    for row in _csv.DictReader(f):
        C("enumerator_list", row["name"], f"{row['name']} ({row['role']})",
          f"{row['name']} ({row['role']})", team_code=row["team_code"])

# yes/no and standard sentinel-coded lists
for n, en, ha in [("1", "Yes", "Ee"), ("2", "No", "A'a")]:
    C("yes_no", n, en, ha)
for n, en, ha in [("1", "Yes", "Ee"), ("2", "No", "A'a"), ("8", "Do not know", "Ban sani ba")]:
    C("yes_no_dk", n, en, ha)

for n, en, ha in [("1", "Head", "Shugaba"), ("2", "Spouse", "Miji/Mata"),
                   ("3", "Son or daughter", "Ɗa ko 'ya"), ("4", "Parent", "Iyaye"),
                   ("5", "Other relative", "Wani dangi"), ("6", "Not related", "Ba dangi ba")]:
    C("relationship_list", n, en, ha)

C("sex_list", "1", "Male", "Namiji")
C("sex_list", "2", "Female", "Mace")

for n, en, ha in [("1", "Completed", "An kammala"), ("2", "Refused", "An ƙi"),
                   ("3", "No competent adult after three visits", "Babu babban da zai amsa bayan ziyara uku"),
                   ("4", "Dwelling vacant or demolished", "Gidan babu kowa ko an rushe")]:
    C("visit_result", n, en, ha)

C("consent_result", "1", "Consent given", "An amince")
C("consent_result", "2", "Consent refused", "An ƙi amincewa")

C("measure_status", "measured", "Measured", "An auna")
C("measure_status", "not_measured", "Not measured", "Ba a auna ba")

C("measure_position", "recumbent", "Recumbent length", "Kwance")
C("measure_position", "standing", "Standing height", "Tsaye")

C("photo_result", "1", "Yes", "Ee")
C("photo_result", "2", "No, not available", "A'a, babu")
C("photo_result", "3", "Caregiver declined", "Mai kula ya ƙi")

# 4.13 antibiotic list: NO controlled medicine code list was supplied in the data pack.
# Only 'Other, specify' (96) is implemented; see design note "Defects found" (D6).
C("antibiotic_list", "96", "Other (specify)", "Wani (ƙayyade)")

for n, en, ha in [("1", "Caregiver refused", "Mai kula ya ƙi"), ("2", "Child absent", "Yaro ba ya nan"),
                   ("3", "Unable to produce", "Ba a iya samu ba"), ("4", "Container spoiled", "Kwalba ta lalace"),
                   ("96", "Other", "Wani")]:
    C("no_specimen_reason", n, en, ha)

water_opts = [("1","Piped into dwelling","Bututun ruwa cikin gida"),("2","Piped into compound","Bututun ruwa cikin gida-gida"),
              ("3","Public tap or standpipe","Famfo na jama'a"),("4","Tube well or borehole","Rijiyar bututu"),
              ("5","Protected dug well","Rijiya mai kariya"),("6","Unprotected dug well","Rijiya marar kariya"),
              ("7","Protected spring","Marmaro mai kariya"),("8","Unprotected spring","Marmaro marar kariya"),
              ("9","Rainwater","Ruwan sama"),("10","Tanker or cart","Tanka ko keke"),("11","Surface water","Ruwan sama a saman ƙasa")]
for n, en, ha in water_opts:
    C("water_source_list", n, en, ha)

toilet_opts = [("1","Flush to sewer","Fasa zuwa magudanar ruwa"),("2","Flush to septic tank","Fasa zuwa tankin najasa"),
               ("3","Flush to pit latrine","Fasa zuwa rami"),("4","Ventilated improved pit","Rami mai iska"),
               ("5","Pit latrine with slab","Rami da bene"),("6","Pit latrine without slab","Rami ba tare da bene ba"),
               ("7","Composting toilet","Bayan gida na taki"),("8","Bucket","Bokiti"),("9","No facility or bush","Babu ko daji")]
for n, en, ha in toilet_opts:
    C("toilet_list", n, en, ha)

for n, en, ha in [("1","Observed, soap and water","An gani, sabulu da ruwa"),
                   ("2","Reported only, not observed","An ruwaito kawai, ba a gani ba"),
                   ("3","Not present","Babu")]:
    C("handwashing_list", n, en, ha)

for n, en, ha in [("A","Radio","Rediyo"),("B","Television","Talabijin"),("C","Mobile telephone","Wayar hannu"),
                   ("D","Bicycle","Keke"),("E","Motorcycle","Babur"),("F","Car or truck","Mota ko babbar mota"),
                   ("G","Refrigerator","Firiji"),("H","None of these","Babu ɗayansu")]:
    C("assets_list", n, en, ha)

# ---------------------------------------------------------------------------
# SETTINGS SHEET
# ---------------------------------------------------------------------------
ws_set = wb.create_sheet("settings")
ws_set.append(["form_title", "form_id", "version", "default_language", "style"])
ws_set.append(["Integrated Child Health and AMR Survey 2026 - Household Questionnaire",
                "hh2026_v1", "2026060100", "Hausa (ha)", "pages"])

# Font formatting
for sheet in (ws_survey, ws_ch, ws_set):
    for row in sheet.iter_rows(min_row=1, max_row=1):
        for cell in row:
            cell.font = Font(bold=True, name="Arial", size=10)
    for row in sheet.iter_rows(min_row=2):
        for cell in row:
            cell.font = Font(name="Arial", size=10)

wb.save("/home/claude/build/HH2026_XLSForm.xlsx")
print("Saved full form. survey rows:", ws_survey.max_row, "choice rows:", ws_ch.max_row)
