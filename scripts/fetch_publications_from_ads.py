"""Write papers/publications.yml, the paper list rendered by papers/index.qmd and index.qmd.

The papers come from one NASA ADS search, with the API token read from the
ADS_API_KEY environment variable. The hand-written papers/extra.yml adds the
papers that ADS does not have and overrides fields of the ones it has.
"""

import os
import re
from pathlib import Path

import requests
import yaml

papers_dir = Path(__file__).resolve().parent.parent / "papers"
extra = yaml.safe_load((papers_dir / "extra.yml").read_text())

response = requests.get(
    "https://api.adsabs.harvard.edu/v1/search/query",
    headers={"Authorization": f"Bearer {os.environ['ADS_API_KEY']}"},
    params={
        "q": 'author:"Kabalan, W"',
        "fl": "bibcode,title,author,pub,pubdate,year,doi,identifier,abstract,doctype",
        "rows": 2000,
        "sort": "date desc",
    },
    timeout=60,
)
response.raise_for_status()
records = response.json()["response"]["docs"]
print(f"ADS returned {len(records)} records", flush=True)

papers = list(extra["papers"])
for record in records:
    if record["bibcode"] in extra["exclude"]:
        continue

    # The arXiv id is in the identifiers ("arXiv:2612.00177" or "2612.00177")
    # and in the arXiv DOI ("10.48550/arXiv.2612.00177").
    arxiv_id = None
    for identifier in record.get("identifier", []) + record.get("doi", []):
        match = re.fullmatch(r"(?:arXiv:|10\.48550/arXiv\.)?(\d{4}\.\d{4,5})", identifier)
        if match:
            arxiv_id = match.group(1)
    journal_dois = [doi for doi in record.get("doi", []) if not doi.startswith("10.48550/")]

    paper = {
        "title": record["title"][0],
        "authors": record["author"],
        "venue": record["pub"],
        "year": record["year"],
        "pubdate": record["pubdate"],
        "abstract": record.get("abstract"),
        "arxiv": f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else None,
        "ads": f"https://scixplorer.org/abs/{record['bibcode']}",
        "doi": f"https://doi.org/{journal_dois[0]}" if journal_dois else None,
    }

    override = {}
    for key in [arxiv_id, *record.get("doi", [])]:
        if key in extra["overrides"]:
            override = extra["overrides"][key]
    paper.update({field: value for field, value in override.items() if field != "status"})
    if record["doctype"] == "eprint" and "status" in override:
        paper["venue"] = override["status"]

    papers.append(paper)

# Newest first; papers without a publication date (in preparation) come first.
papers.sort(key=lambda paper: paper.get("pubdate", "9999"), reverse=True)

for paper in papers:
    authors = []
    for name in paper["authors"]:
        last, _, first = name.partition(", ")
        initials = " ".join(part[0] + "." for part in first.split())
        author = f"{last}, {initials}" if initials else last
        authors.append(f"<strong>{author}</strong>" if last == "Kabalan" else author)
    if len(authors) > 1:
        authors[-1] = "and " + authors[-1]
    paper["authors"] = ", ".join(authors)
    paper["group"] = paper.get("year", "In preparation")
    print(f"{paper['group']}: {paper['title']}", flush=True)

(papers_dir / "publications.yml").write_text(
    yaml.safe_dump(papers, allow_unicode=True, sort_keys=False, width=1000)
)
print(f"Wrote {len(papers)} papers to {papers_dir / 'publications.yml'}", flush=True)
