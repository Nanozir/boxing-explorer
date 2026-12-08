"""Build data.json from research/*.json + photos, make thumbnails, build credits.json. By NanPan.
Run from anywhere: python3 tools/build_data.py
"""
import json, os, glob, sys
from PIL import Image

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)

ORDER = ["stance", "guard", "step-and-drag", "pivot", "in-and-out",
         "jab", "cross", "lead-hook", "uppercut",
         "one-two", "one-two-three", "slip-and-counter",
         "shadowboxing", "solo-footwork-drills",
         "jump-rope", "bodyweight-circuit", "warm-up-and-care",
         "hand-wraps-and-gloves", "safe-training-space"]

NAMES = {"stance": "Boxing stance", "guard": "The guard", "step-and-drag": "Basic step", "pivot": "The pivot",
         "in-and-out": "Moving in and out", "jab": "Jab", "cross": "Cross", "lead-hook": "Lead hook", "uppercut": "Uppercut",
         "one-two": "The 1-2", "one-two-three": "The 1-2-3", "slip-and-counter": "Slip and counter",
         "shadowboxing": "Shadowboxing", "solo-footwork-drills": "Footwork drills", "jump-rope": "Jump rope",
         "bodyweight-circuit": "Bodyweight circuit", "warm-up-and-care": "Warm-up and care",
         "hand-wraps-and-gloves": "Wraps and gloves", "safe-training-space": "Training safely alone"}
entries = {}
for f in sorted(glob.glob("research/*.json")):
    for e in json.load(open(f)):
        entries[e["id"]] = e
missing = [i for i in ORDER if i not in entries]
if missing:
    print("missing entries:", missing, file=sys.stderr)

photos = json.load(open("img/credits-main.json")) if os.path.exists("img/credits-main.json") else []
by = {c["entry"]: c for c in photos}
os.makedirs("img/t", exist_ok=True)

data, used = [], []
for n, i in enumerate([i for i in ORDER if i in entries], 1):
    e = entries[i]
    e["no"] = f"{e['category']}-{n:02d}"
    if i in NAMES and e["name"] != NAMES[i]:
        if e["name"] not in e.get("aka", []): e.setdefault("aka", []).append(e["name"])
        e["name"] = NAMES[i]
    e["related"] = [r for r in e.get("related", []) if r in entries and r != i]
    c = by.get(i)
    if c and os.path.exists(c["file"]):
        t = f"img/t/{i}.jpg"
        im = Image.open(c["file"]).convert("RGB")
        im.thumbnail((480, 320)); im.save(t, "JPEG", quality=78, progressive=True)
        e["photo"] = {k: c.get(k, "") for k in ("file", "title", "creator", "license", "license_url", "source_url", "alt")}
        e["photo"]["thumb"] = t
        used.append(c)
    else:
        e.pop("photo", None)
    data.append(e)

HEROES = ["hero-3"]  # heroes actually used by index.html
used += [c for c in photos if c["entry"] in HEROES and os.path.exists(c["file"])]
json.dump(data, open("data.json", "w"), ensure_ascii=False, separators=(",", ":"))
json.dump(used, open("credits.json", "w"), ensure_ascii=False, indent=1)
print(len(data), "entries;", sum(1 for e in data if "photo" in e), "with photos;", len(used), "credits")
