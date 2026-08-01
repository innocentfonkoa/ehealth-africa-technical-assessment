#!/usr/bin/env python3
"""Generates codebook.csv from the built XLSForm's survey sheet, walking
group/repeat nesting to assign each field to its flattened analysis table
(household / roster / child_module)."""
import openpyxl, csv

wb = openpyxl.load_workbook('HH2026_XLSForm.xlsx')
ws = wb['survey']
headers = [c.value for c in ws[1]]
idx = {h: i for i, h in enumerate(headers)}
rows = list(ws.iter_rows(min_row=2, values_only=True))

in_roster = in_child_module = in_specimen = False
out = []
for r in rows:
    t, n = r[idx['type']], r[idx['name']]
    label = r[idx['label::English (en)']]
    if not t:
        continue
    if t == "begin_repeat" and n == "roster":
        in_roster = True; continue
    if t == "end_repeat" and n == "roster_end":
        in_roster = False; continue
    if t == "begin_group" and n == "child_module":
        in_child_module = True; continue
    if t == "end_group" and n == "child_module_end":
        in_child_module = False; continue
    if t == "begin_group" and n == "specimen":
        in_specimen = True; continue
    if t == "end_group" and n == "specimen_end":
        in_specimen = False; continue
    if t.startswith("begin_") or t.startswith("end_"):
        continue
    if t in ("start", "end", "today", "deviceid") or not n:
        continue

    table = "child_module" if (in_child_module or in_specimen) else ("roster" if in_roster else "household")
    out.append({
        "table": table, "field_name": n, "xlsform_type": t,
        "label_en": label or "",
        "derived_or_collected": "derived (calculated, not directly entered)" if t == "calculate" else "collected",
    })

with open('codebook.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=["table", "field_name", "xlsform_type", "label_en", "derived_or_collected"])
    w.writeheader()
    w.writerows(out)
print("codebook rows:", len(out))
