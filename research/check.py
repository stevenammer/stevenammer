"""Check the research index against the pages it points to.

Every entry names a page, the exact version of that page, and words that must be on it.
This downloads each page at that version and looks. Needs Python 3 and the internet.

    python3 research/check.py
"""
import json, pathlib, sys, urllib.request

HERE = pathlib.Path(__file__).parent
entries = json.loads((HERE / "index.json").read_text())["experiments"]
ids, pages, bad = [e["id"] for e in entries], {}, []
if len(set(ids)) != len(ids):
    bad.append("two entries share an id")
readable = (HERE / "README.md").read_text()
for e in entries:
    v = e["evidence"]
    url = v["repo"].replace("github.com", "raw.githubusercontent.com") + f"/{v['commit']}/{v['path']}"
    try:
        if url not in pages:
            pages[url] = urllib.request.urlopen(url, timeout=30).read().decode()
        if not v["must_contain"] or v["must_contain"] not in pages[url]:
            bad.append(f"{e['id']}: the page doesn't say {v['must_contain']!r}")
    except Exception as err:
        bad.append(f"{e['id']}: couldn't open {url} ({err})")
    if e["superseded_by"] and e["superseded_by"] not in ids:
        bad.append(f"{e['id']}: replaced by {e['superseded_by']!r}, which isn't in the index")
    if e["question"] not in readable or e["finding"] not in readable:
        bad.append(f"{e['id']}: README.md and index.json don't match")
print("\n".join(bad) or f"OK: {len(entries)} entries, {len(pages)} pages, every quoted line is there")
sys.exit(bool(bad))
