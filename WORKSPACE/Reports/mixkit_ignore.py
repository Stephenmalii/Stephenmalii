import json, glob, os
out = ["# Mixkit audio must not be redistributed on its own (public repo). Re-download with fetch_mixkit.sh"]
for rj in glob.glob("WORKSPACE/Agent_*/results.json"):
    d = os.path.dirname(rj)
    try: items = json.load(open(rj))
    except Exception: continue
    for it in items:
        f = (it.get("file") or "").strip()
        blob = " ".join(str(it.get(k,"")) for k in ("source_url","download_url","licence"))
        if f and "mixkit" in blob.lower():
            out.append("/" + os.path.join(d, "downloads", os.path.basename(f)))
open(".gitignore_mixkit_workspace", "w").write("\n".join(out) + "\n")
print(len(out) - 1)
