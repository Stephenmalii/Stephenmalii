import csv, os, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "15_Prospecting_CRM_Template.xlsx")
HDR = Font(bold=True, color="FFFFFF"); FILL = PatternFill("solid", fgColor="1F3864")
thin = Side(style="thin", color="BFBFBF")

COLS = [("Lead ID",10),("Business name",26),("Website",28),("Industry",18),("Service category",22),("Country",14),
 ("Company size",14),("Decision-maker",20),("Job title",20),("Public business email",28),("Contact source",22),
 ("Email discovery method",22),("Email verification status",20),("LinkedIn profile",28),("Social media profile",28),
 ("Identified business need",34),("Buying signal",30),("Evidence URL",30),("Personalization angle",34),
 ("Recommended service",22),("Proposed offer",28),("Portfolio or sample to provide",28),("Email subject",28),
 ("Outreach date",13),("First follow-up date",13),("Second follow-up date",13),("Reply status",16),
 ("Conversation status",20),("Next action",28),("Notes",36),("Fit score (0-10)",10),("Deal value (USD)",12)]

LISTS = {
 "Service category": ["Resume / CV writing","LinkedIn profile optimisation","Cover letters","Content / SEO writing","Copywriting","Email marketing","Ghostwriting","Scriptwriting","Website design / redesign","Shopify / e-commerce","WordPress","Webflow / Framer","Landing pages","App / SaaS development","No-code development","Graphic design / branding","UI / UX design","Video editing","Short-form video","Podcast editing","Motion graphics / animation","Social media management","Paid ads (Meta/Google)","SEO","Virtual assistance","Appointment setting / SDR","Bookkeeping","AI & automation","AI chatbot / agent","Data analysis / Power BI","Excel automation","Translation / localisation","Consulting / coaching","Other"],
 "Country": ["United States","United Kingdom","Canada","Australia","Ireland","Germany","Netherlands","Other EU","UAE","South Africa","Nigeria","New Zealand","Other"],
 "Company size": ["Solo / 1","2-10","11-50","51-200","201-1000","1000+","Individual (B2C)","Unknown"],
 "Contact source": ["Company website - contact page","Company website - team/about page","Google Business Profile","LinkedIn (public)","Instagram bio / contact button","Facebook page","X profile","Job post","Press release / news","Business directory","Podcast / guest bio","Referral","Inbound","Other"],
 "Email discovery method": ["Publicly listed on website","Publicly listed elsewhere","Tool-discovered (Hunter)","Tool-discovered (Apollo)","Tool-discovered (Snov.io)","Tool-discovered (Prospeo)","Tool-discovered (other)","Pattern inferred - needs verification","Contact form only","Not found"],
 "Email verification status": ["Not checked","Valid","Catch-all / accept-all","Risky","Unknown","Invalid","Role address","Verification pending"],
 "Reply status": ["No reply","Auto-reply / OOO","Positive","Neutral / question","Referral to other person","Not now","Negative","Unsubscribe request","Bounced"],
 "Conversation status": ["New","Researching","Qualified","Contact found","Verification pending","Ready to contact","Contacted","Replied","Interested","Meeting scheduled","Proposal sent","Won","Lost","Not suitable","Do not contact"],
}

wb = Workbook()

# --- README
r = wb.active; r.title = "README"
readme = [
 "PROSPECTING CRM TEMPLATE - how to use",
 "",
 "1. 'Leads' is the working sheet. One row = one business (or one individual buyer). It is intentionally EMPTY - never add invented leads.",
 "2. Dropdowns exist for Service category, Country, Company size, Contact source, Email discovery method, Email verification status, Reply status, Conversation status.",
 "3. Only record an email in 'Public business email' if it is publicly listed OR found by a legitimate tool. Mark how in 'Email discovery method', and record verifier output in 'Email verification status'. Send only to Valid (or carefully to Catch-all in small volume).",
 "4. 'Evidence URL' must point to the page proving the buying signal (job post, outdated blog, missing booking page, etc.). No evidence = do not pitch that problem.",
 "5. Follow-up dates fill automatically when you type an Outreach date (+4 and +10 days). Overwrite if needed.",
 "6. Rows turn green when Won, red when Do not contact / Not suitable / Lost, amber when a follow-up date is today or past and status is still Contacted.",
 "7. Anyone who asks to stop: set Conversation status = 'Do not contact' and copy the email to 'Suppression list'. Never email them again from any inbox.",
 "8. 'Dashboard' counts every status and weekly activity automatically.",
 "9. 'Research_Demonstrations' holds the genuine unsent prospect demonstrations from the research (public data only).",
 "10. Fit score guide (0-10): +3 clear observable need, +2 buying signal in last 90 days, +2 decision-maker identified, +1 budget indicator (team/ads/funding), +1 market accessible from Nigeria, +1 contact verified.",
]
for i, line in enumerate(readme, 1):
    c = r.cell(row=i, column=1, value=line)
    if i == 1: c.font = Font(bold=True, size=14)
r.column_dimensions["A"].width = 140

# --- Lists sheet
L = wb.create_sheet("Lists")
for j, (k, vals) in enumerate(LISTS.items(), 1):
    L.cell(row=1, column=j, value=k).font = Font(bold=True)
    for i, v in enumerate(vals, 2): L.cell(row=i, column=j, value=v)
    L.column_dimensions[get_column_letter(j)].width = 30

# --- Leads
ws = wb.create_sheet("Leads", 1)
names = [c for c, _ in COLS]
for j, (name, w) in enumerate(COLS, 1):
    c = ws.cell(row=1, column=j, value=name); c.font = HDR; c.fill = FILL
    c.alignment = Alignment(wrap_text=True, vertical="center"); ws.column_dimensions[get_column_letter(j)].width = w
ws.row_dimensions[1].height = 34
ws.freeze_panes = "C2"
N = 500
col = {n: get_column_letter(i+1) for i, n in enumerate(names)}
for i in range(2, N+2):
    ws[f"{col['Lead ID']}{i}"] = f'=IF(B{i}="","","L-"&TEXT(ROW()-1,"0000"))'
    o = col["Outreach date"]
    ws[f"{col['First follow-up date']}{i}"] = f'=IF({o}{i}="","",{o}{i}+4)'
    ws[f"{col['Second follow-up date']}{i}"] = f'=IF({o}{i}="","",{o}{i}+10)'
    for d in ("Outreach date","First follow-up date","Second follow-up date"):
        ws[f"{col[d]}{i}"].number_format = "yyyy-mm-dd"
for j, k in enumerate(LISTS.keys(), 1):
    letter = get_column_letter(j)
    dv = DataValidation(type="list", formula1=f"=Lists!${letter}$2:${letter}${len(LISTS[k])+1}", allow_blank=True)
    ws.add_data_validation(dv); dv.add(f"{col[k]}2:{col[k]}{N+1}")
dv = DataValidation(type="whole", operator="between", formula1="0", formula2="10", allow_blank=True)
ws.add_data_validation(dv); dv.add(f"{col['Fit score (0-10)']}2:{col['Fit score (0-10)']}{N+1}")
cs = col["Conversation status"]; last = get_column_letter(len(COLS))
rng = f"A2:{last}{N+1}"
ws.conditional_formatting.add(rng, FormulaRule(formula=[f'${cs}2="Won"'], fill=PatternFill("solid", fgColor="C6EFCE")))
ws.conditional_formatting.add(rng, FormulaRule(formula=[f'OR(${cs}2="Do not contact",${cs}2="Not suitable",${cs}2="Lost")'], fill=PatternFill("solid", fgColor="F8CBAD")))
f1 = col["First follow-up date"]
ws.conditional_formatting.add(rng, FormulaRule(formula=[f'AND(${cs}2="Contacted",${f1}2<>"",${f1}2<=TODAY())'], fill=PatternFill("solid", fgColor="FFE699")))
ws.auto_filter.ref = f"A1:{last}{N+1}"

# --- Suppression list
S = wb.create_sheet("Suppression_List")
for j, h in enumerate(["Email or domain","Business","Date added","Reason (unsubscribe / bounce / complaint / asked to stop)"], 1):
    c = S.cell(row=1, column=j, value=h); c.font = HDR; c.fill = FILL; S.column_dimensions[get_column_letter(j)].width = 34

# --- Activity log
A = wb.create_sheet("Daily_Activity_Log")
ah = ["Date","Prospects researched","Prospects qualified","Contacts verified","First-touch emails sent","LinkedIn/DM touches","Follow-ups sent","Job applications","Recruiter messages","Replies","Positive replies","Calls booked","Proposals sent","Won","Revenue (USD)","Notes / what I learned"]
for j, h in enumerate(ah, 1):
    c = A.cell(row=1, column=j, value=h); c.font = HDR; c.fill = FILL; c.alignment = Alignment(wrap_text=True)
    A.column_dimensions[get_column_letter(j)].width = 14 if j < 16 else 40
A.row_dimensions[1].height = 34
for i in range(2, 33): A.cell(row=i, column=1).number_format = "yyyy-mm-dd"
A.cell(row=34, column=1, value="TOTAL").font = Font(bold=True)
for j in range(2, 16):
    L_ = get_column_letter(j); A.cell(row=34, column=j, value=f"=SUM({L_}2:{L_}33)").font = Font(bold=True)
A.cell(row=36, column=1, value="Reply rate (replies / first-touch)"); A.cell(row=36, column=2, value="=IFERROR(J34/E34,0)").number_format="0.0%"
A.cell(row=37, column=1, value="Positive reply rate"); A.cell(row=37, column=2, value="=IFERROR(K34/E34,0)").number_format="0.0%"
A.cell(row=38, column=1, value="Positive -> call"); A.cell(row=38, column=2, value="=IFERROR(L34/K34,0)").number_format="0.0%"
A.cell(row=39, column=1, value="Proposal -> won"); A.cell(row=39, column=2, value="=IFERROR(N34/M34,0)").number_format="0.0%"
A.column_dimensions["A"].width = 34

# --- Dashboard
D = wb.create_sheet("Dashboard", 1)
D["A1"] = "PIPELINE DASHBOARD"; D["A1"].font = Font(bold=True, size=14)
D["A3"] = "Conversation status"; D["B3"] = "Count"; D["A3"].font = D["B3"].font = Font(bold=True)
for i, s in enumerate(LISTS["Conversation status"], 4):
    D.cell(row=i, column=1, value=s); D.cell(row=i, column=2, value=f'=COUNTIF(Leads!{cs}:{cs},A{i})')
base = 4 + len(LISTS["Conversation status"]) + 1
D.cell(row=base, column=1, value="Reply status").font = Font(bold=True)
rs = col["Reply status"]
for i, s in enumerate(LISTS["Reply status"], base+1):
    D.cell(row=i, column=1, value=s); D.cell(row=i, column=2, value=f'=COUNTIF(Leads!{rs}:{rs},A{i})')
b2 = base + len(LISTS["Reply status"]) + 2
D.cell(row=b2, column=1, value="By service category").font = Font(bold=True)
sc = col["Service category"]
for i, s in enumerate(LISTS["Service category"], b2+1):
    D.cell(row=i, column=1, value=s); D.cell(row=i, column=2, value=f'=COUNTIF(Leads!{sc}:{sc},A{i})')
D["D3"] = "Key ratios"; D["D3"].font = Font(bold=True)
D["D4"] = "Total leads"; D["E4"] = f'=COUNTA(Leads!B2:B{N+1})'
D["D5"] = "Contacted or beyond"; D["E5"] = "=SUM(B10:B16)"
D["D6"] = "Won"; D["E6"] = "=B15"
D["D7"] = "Pipeline value (USD, Proposal sent)"; dv_ = col["Deal value (USD)"]; D["E7"] = f'=SUMIF(Leads!{cs}:{cs},"Proposal sent",Leads!{dv_}:{dv_})'
D["D8"] = "Won value (USD)"; D["E8"] = f'=SUMIF(Leads!{cs}:{cs},"Won",Leads!{dv_}:{dv_})'
D.column_dimensions["A"].width = 32; D.column_dimensions["D"].width = 36; D.column_dimensions["E"].width = 14

# --- Research demonstrations
R = wb.create_sheet("Research_Demonstrations")
demo = os.path.join(ROOT, "_sources", "live_demos.csv")
R["A1"] = "UNSENT research demonstrations built from public information only (see 05_Prospect_Scouting_and_Lead_Generation.md). Emails are only those publicly listed; none verified; none contacted."
R["A1"].font = Font(italic=True)
if os.path.exists(demo):
    with open(demo, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    for i, row in enumerate(rows, 3):
        for j, v in enumerate(row, 1):
            c = R.cell(row=i, column=j, value=v)
            if i == 3: c.font = HDR; c.fill = FILL
    for j in range(1, len(rows[0])+1): R.column_dimensions[get_column_letter(j)].width = 26
wb.save(OUT); print("saved", OUT)
