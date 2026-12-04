#!/usr/bin/env python3
"""Coordinator: merge every agent's results.json, verify audio, dedupe, place files, write reports."""
import csv, hashlib, json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path("/home/user/Stephenmalii")
WS = ROOT / "WORKSPACE"
LIB = ROOT / "SOCIAL MEDIA MUSIC AND SOUND LIBRARY"
LIC = LIB / "15 - Licensing and Attribution Records"
FOLDERS = sorted(p.name for p in LIB.iterdir() if p.is_dir())
SAFE = {"A", "B", "F"}


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,format_name",
                        "-of", "json", str(p)], capture_output=True, text=True)
    try:
        f = json.loads(r.stdout)["format"]
        return float(f.get("duration", 0)), f.get("format_name", "")
    except Exception:
        return 0.0, ""


def folder_for(cat):
    cat = (cat or "").strip()
    if cat in FOLDERS:
        return cat
    m = re.match(r"(\d\d)", cat)
    if m:
        for f in FOLDERS:
            if f.startswith(m.group(1)):
                return f
    return "14 - Alternative Music"


def clean(name):
    return re.sub(r'[\\/:*?"<>|]', "", name).strip()


rows, problems, seen = [], [], {}
for adir in sorted(WS.glob("Agent_*")):
    rj = adir / "results.json"
    if not rj.exists():
        problems.append(f"{adir.name}: no results.json")
        continue
    try:
        items = json.loads(rj.read_text())
    except Exception as e:
        problems.append(f"{adir.name}: bad results.json ({e})")
        continue
    for it in items:
        it["agent"] = adir.name
        fn = (it.get("file") or "").strip()
        it["final_path"] = ""
        if fn:
            src = adir / "downloads" / Path(fn).name
            if not src.exists():
                problems.append(f"{adir.name}: listed file missing: {fn}")
                it["status"] = "Missing file"
            else:
                dur, fmt = probe(src)
                if dur <= 0 or src.stat().st_size < 10_000:
                    problems.append(f"{adir.name}: invalid audio {fn}")
                    it["status"] = "Invalid audio"
                else:
                    h = hashlib.sha256(src.read_bytes()).hexdigest()
                    it["duration_s"] = round(dur, 2)
                    it["format"] = src.suffix.lstrip(".").lower()
                    if h in seen:
                        it["status"] = f"Duplicate of {seen[h]}"
                        it["final_path"] = seen[h]
                    else:
                        dest_dir = LIB / folder_for(it.get("category"))
                        dest = dest_dir / clean(src.name)
                        if dest.exists():  # never overwrite
                            if hashlib.sha256(dest.read_bytes()).hexdigest() != h:
                                dest = dest_dir / clean(f"{src.stem} ({adir.name[:8]}){src.suffix}")
                        if not dest.exists():
                            shutil.copy2(src, dest)
                        rel = str(dest.relative_to(LIB))
                        seen[h] = rel
                        it["final_path"] = rel
        if not fn and str(it.get("status","")).lower()=="downloaded":
            it["status"] = "Found (summary row; see files)"
        rows.append(it)

# ---------- CSV ----------
cols = ["Title", "Artist", "Category", "File Name", "Format", "Download Source", "Licence",
        "Commercial Use", "Attribution Required", "Status", "Class", "Requested Item", "Duration (s)", "Notes"]
with open(LIB / "Music_and_Sound_Library_Inventory.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(cols)
    for r in rows:
        w.writerow([r.get("title", ""), r.get("artist", ""), folder_for(r.get("category")), r.get("final_path", ""),
                    r.get("format", "") if r.get("final_path") else "", r.get("source_url", ""), r.get("licence", ""),
                    r.get("commercial_use", ""), r.get("attribution_required", ""), r.get("status", ""),
                    r.get("class", ""), r.get("requested_item", ""), r.get("duration_s", ""), r.get("notes", "")])

# ---------- Licensing ----------
lines = ["# Licensing and Attribution", "",
         "Classes: A free commercial, no attribution | B free commercial, attribution required | C personal/non-commercial only | "
         "D paid licence | E copyrighted, no free authorised download | F legal alternative | G unverified", "",
         "Only files whose licence is A or B (including F alternatives licensed A/B) are cleared for business content.", "",
         "## Credits to paste in captions/descriptions (attribution required)", ""]
for r in rows:
    if r.get("final_path") and (r.get("attribution_required") or "").lower().startswith("y"):
        lines.append(f"- **{r['final_path']}**: {r.get('attribution_text') or r.get('licence')}")
lines += ["", "## Every downloaded file", "", "| File | Licence | Class | Commercial | Source |", "|---|---|---|---|---|"]
for r in rows:
    if r.get("final_path") and not str(r.get("status", "")).startswith("Duplicate"):
        lines.append(f"| {r['final_path']} | {r.get('licence','')} ([link]({r.get('licence_url','')})) | {r.get('class','')} | "
                     f"{r.get('commercial_use','')} | {r.get('source_url','')} |")
txt = "\n".join(lines) + "\n"
(LIB / "Licensing_and_Attribution.md").write_text(txt, encoding="utf-8")
(LIC / "Licensing_and_Attribution.md").write_text(txt, encoding="utf-8")
(LIC / "all_results.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")

# ---------- Reports ----------
def table(sub):
    out = ["| Requested | Title — Artist | Class | Status | File | Notes |", "|---|---|---|---|---|---|"]
    for r in sub:
        n = (r.get("notes") or "").replace("|", "/").replace("\n", " ")[:220]
        out.append(f"| {r.get('requested_item','')} | {r.get('title','')} — {r.get('artist','')} | {r.get('class','')} | "
                   f"{r.get('status','')} | {r.get('final_path','')} | {n} |")
    return "\n".join(out)

music = [r for r in rows if folder_for(r.get("category")) != "13 - Sound Effects"]
sfx = [r for r in rows if folder_for(r.get("category")) == "13 - Sound Effects"]
(LIB / "Music_Download_Report.md").write_text("# Music Download Report\n\n" + table(music) + "\n", encoding="utf-8")
(LIB / "Sound_Effects_Report.md").write_text("# Sound Effects Report\n\n" + table(sfx) + "\n", encoding="utf-8")

files = [r for r in rows if r.get("final_path") and not str(r.get("status", "")).startswith("Duplicate")]
print(f"rows={len(rows)} unique_files={len(files)} duplicates={sum(1 for r in rows if str(r.get('status','')).startswith('Duplicate'))}")
print("by class:", {c: sum(1 for r in rows if r.get('class') == c) for c in 'ABCDEFG'})
print("problems:", *problems, sep="\n  ")
