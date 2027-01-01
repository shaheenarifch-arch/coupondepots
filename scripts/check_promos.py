"""Checks promos.json before it is pushed. Exits with an error if anything would break or mislead.
Format help: automation/README.md"""
import datetime, io, json, pathlib, re, sys, zipfile
root = pathlib.Path(__file__).resolve().parent.parent
p = json.loads((root / "promos.json").read_text(encoding="utf-8"))
z = zipfile.ZipFile(root / "source.zip")
build = z.read("build.py").decode()
ids = lambda name: set(map(int, re.findall(r"\d+", re.search(rf"^{name} = \{{(.*?)\}}", build, re.M).group(1))))
closed = ids("BLOCKED_MIDS") | ids("CLOSED_MIDS")
known = {b["mid"] for b in p["brands"]} | {s["mid"] for s in json.loads(z.read("stores.json"))["stores"]}
err, seen = [], set()
slugs = [b["slug"] for b in p["brands"]]
err += [f"store listed twice: {s}" for s in set(slugs) if slugs.count(s) > 1]
today = datetime.date.today().isoformat()
for o in p["offers"]:
    who = f'{o.get("mid")} {o.get("code") or o.get("title")}'
    for k in ("mid", "value", "title", "listed"):
        if not o.get(k): err.append(f"{who}: missing {k}")
    for k in ("listed", "starts", "expires"):
        if o.get(k):
            try: datetime.date.fromisoformat(o[k])
            except ValueError: err.append(f"{who}: bad date {o[k]}")
    if o.get("listed", "") > today: err.append(f"{who}: listed in the future")
    if (o.get("expires") or "9999") < today: continue
    if o["mid"] not in known: err.append(f"{who}: unknown store")
    if o["mid"] in closed: err.append(f"{who}: closed or blocked program")
    key = (o["mid"], o.get("code") or o["title"])
    if key in seen: err.append(f"{who}: listed twice")
    seen.add(key)
    c = o.get("calc")
    if c:
        if not any(k in c for k in ("pct", "amt", "tiers", "ptiers")): err.append(f"{who}: calc has no rule")
        if c.get("pct") and not 0 < c["pct"] < 100: err.append(f"{who}: odd percentage")
        if not o.get("code") and not c.get("auto"): err.append(f"{who}: calc without a code needs auto")
print("\n".join(err) or f"promos.json is fine: {len(seen)} offers running")
sys.exit(1 if err else 0)
