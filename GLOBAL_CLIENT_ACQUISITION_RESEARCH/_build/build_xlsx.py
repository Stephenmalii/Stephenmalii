import csv, glob, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import ColorScaleRule

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_sources")
HDR = Font(bold=True, color="FFFFFF"); FILL = PatternFill("solid", fgColor="1F3864")

def read(p):
    with open(p, newline="", encoding="utf-8-sig") as f:
        return [r for r in csv.reader(f) if any(x.strip() for x in r)]

def sheet(ws, rows, widths=None, wrap=True):
    for i, row in enumerate(rows, 1):
        for j, v in enumerate(row, 1):
            try:
                if i > 1 and v.strip() and v.strip().lstrip("-").replace(".","",1).isdigit(): v = float(v) if "." in v else int(v)
            except Exception: pass
            c = ws.cell(row=i, column=j, value=v)
            c.alignment = Alignment(wrap_text=wrap, vertical="top")
            if i == 1: c.font = HDR; c.fill = FILL
    for j in range(1, len(rows[0])+1):
        ws.column_dimensions[get_column_letter(j)].width = (widths or {}).get(j, 22)
    ws.freeze_panes = "B2"; ws.auto_filter.ref = ws.dimensions

def readme(wb, lines):
    r = wb.active; r.title = "README"
    for i, l in enumerate(lines, 1):
        c = r.cell(row=i, column=1, value=l)
        if i == 1: c.font = Font(bold=True, size=14)
    r.column_dimensions["A"].width = 150

# 02 matrix
p = os.path.join(SRC, "skill_matrix.csv")
if os.path.exists(p):
    rows = read(p); hdr = rows[0]
    wb = Workbook()
    readme(wb, ["FREELANCE SKILLS OPPORTUNITY MATRIX",
      "Scores (1-5) are research inferences by the research team from the cited evidence; they are not measured statistics.",
      "Price ranges are ADVERTISED prices from the cited pages (date checked 2026-12). They are not reported earnings.",
      "competition: 5 = very crowded. ai_exposure: High = strong price pressure from AI.",
      "Opportunity score (Scored sheet) = demand + purchasing power + recurring + intl accessibility + cold-email suitability + scalability + ease of entry - competition. Ranges roughly 2-30.",
      "See 08_Industry_Specific_Client_Acquisition.md for full evidence and the prioritised shortlist."])
    ws = wb.create_sheet("Matrix"); sheet(ws, rows, {1:30,2:22,7:24,8:40,19:50})
    # scored
    idx = {h.split("(")[0].strip(): i for i, h in enumerate(hdr)}
    def g(r, k):
        try: return float(r[idx[k]])
        except Exception: return 0
    sc = []
    for r in rows[1:]:
        s = g(r,"market_demand")+g(r,"buyer_purchasing_power")+g(r,"recurring_potential")+g(r,"international_accessibility_from_nigeria")+g(r,"cold_email_suitability")+g(r,"scalability")+g(r,"ease_of_entry")-g(r,"competition")
        sc.append([r[0], r[1], s, r[idx.get("time_to_first_client",0)] if "time_to_first_client" in idx else "", r[idx["ai_exposure"]] if "ai_exposure" in idx else "", r[idx["beginner_friendly"]] if "beginner_friendly" in idx else "", r[idx["advertised_price_range_usd"]] if "advertised_price_range_usd" in idx else ""])
    sc.sort(key=lambda x: -x[2])
    ws2 = wb.create_sheet("Scored_Ranking")
    sheet(ws2, [["service","category","opportunity_score","time_to_first_client","ai_exposure","beginner_friendly","advertised_price_range_usd"]] + [[a,b,str(c),d,e,f,h] for a,b,c,d,e,f,h in sc], {1:34,2:22,7:40})
    ws2.conditional_formatting.add(f"C2:C{len(sc)+1}", ColorScaleRule(start_type="min", start_color="F8696B", mid_type="percentile", mid_value=50, mid_color="FFEB84", end_type="max", end_color="63BE7B"))
    # views
    for name, key in [("Beginner_Friendly","beginner_friendly"),("Partnership_Sellable","partnership_sellable"),("Remote_Job_Suitable","remote_employment_suitable")]:
        if key in idx:
            ws3 = wb.create_sheet(name); sheet(ws3, [hdr] + [r for r in rows[1:] if r[idx[key]].strip().upper().startswith("Y")], {1:30,8:40,19:50})
    wb.save(os.path.join(ROOT, "02_Freelance_Skills_Opportunity_Matrix.xlsx")); print("02 ok", len(rows)-1)

# 16 tools
p = os.path.join(SRC, "tools.csv")
if os.path.exists(p):
    rows = read(p); hdr = rows[0]
    wb = Workbook()
    readme(wb, ["TOOLS AND SOFTWARE COMPARISON", "Prices checked around 2026-12-03 from each pricing_url; vendors change pricing often - re-check before paying.",
      "nigeria_relevance notes access and payment issues (Nigerian cards, PayPal, Stripe availability).", "One sheet per category plus 'All'. Narrative and recommended $0 / $30 / $100 stacks: _sources/tools_notes.md and 01_Master_Research_Report.md"])
    ws = wb.create_sheet("All"); sheet(ws, rows, {1:20,3:34,4:40,5:30,6:30,9:36,11:36})
    ci = hdr.index("category")
    cats = []
    for r in rows[1:]:
        if r[ci] not in cats: cats.append(r[ci])
    for c in cats:
        t = "".join(ch for ch in c if ch.isalnum() or ch in " _-")[:30] or "Other"
        ws = wb.create_sheet(t); sheet(ws, [hdr] + [r for r in rows[1:] if r[ci] == c], {1:20,3:34,4:40,5:30,6:30,9:36,11:36})
    wb.save(os.path.join(ROOT, "16_Tools_and_Software_Comparison.xlsx")); print("16 ok", len(rows)-1)

# 19 sources
H = "source_name,url,platform,publication_date,research_date,topic,evidence_type,main_finding,practical_application,confidence".split(",")
allrows, seen, per = [], set(), {}
for p in sorted(glob.glob(os.path.join(SRC, "A*.csv"))):
    ws_id = os.path.basename(p)[:-4]
    rows = read(p)
    if not rows: continue
    h = [x.strip().lower() for x in rows[0]]
    n = 0
    for r in rows[1:]:
        d = {h[i]: (r[i] if i < len(r) else "") for i in range(len(h))}
        key = d.get("url","").strip().rstrip("/")
        if not key or key in seen: continue
        seen.add(key); n += 1
        allrows.append([str(len(allrows)+1), ws_id] + [d.get(k, "") for k in H])
    per[ws_id] = n
wb = Workbook()
readme(wb, ["RESEARCH SOURCE DATABASE", f"Unique sources: {len(allrows)} (deduplicated by URL)", "Evidence types: Official documentation | Independently verifiable evidence | First-person account | Self-reported case study | Expert opinion | Anecdotal discussion | Research inference", "Workstream counts: " + "; ".join(f"{k}={v}" for k,v in per.items())])
ws = wb.create_sheet("Sources"); sheet(ws, [["#","workstream"]+H] + allrows, {1:6,2:22,3:30,4:45,8:26,9:24,10:50,11:45})
# summary
s = wb.create_sheet("Summary_by_Evidence")
from collections import Counter
cnt = Counter(r[8] for r in allrows); cnf = Counter(r[11] for r in allrows)
s.append(["Evidence type","Count"]); [s.append([k,v]) for k,v in cnt.most_common()]
s.append([]); s.append(["Confidence","Count"]); [s.append([k,v]) for k,v in cnf.most_common()]
s.column_dimensions["A"].width = 40
wb.save(os.path.join(ROOT, "19_Research_Source_Database.xlsx")); print("19 ok", len(allrows), per)
