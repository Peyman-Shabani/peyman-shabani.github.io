"""Refresh data/citations.json from Google Scholar (run by GitHub Actions)."""
import json, datetime, sys
from scholarly import scholarly

SCHOLAR_ID = "b6J3g58AAAAJ"
OUT = "data/citations.json"

try:
    author = scholarly.fill(scholarly.search_author_id(SCHOLAR_ID), sections=["basics", "indices", "publications"])
except Exception as e:  # Scholar sometimes blocks automated requests; keep the old file
    print("Google Scholar request failed, keeping previous data:", e)
    sys.exit(0)

papers = {p["bib"]["title"]: p.get("num_citations", 0) for p in author.get("publications", []) if p.get("bib", {}).get("title")}
if not papers:
    print("No publications returned, keeping previous data")
    sys.exit(0)

data = {
    "source": "Google Scholar",
    "updated": datetime.date.today().strftime("%d %b %Y"),
    "total": author.get("citedby"),
    "hindex": author.get("hindex"),
    "papers": papers,
}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=1, ensure_ascii=False)
print(f"Saved {len(papers)} papers, {data['total']} citations")
