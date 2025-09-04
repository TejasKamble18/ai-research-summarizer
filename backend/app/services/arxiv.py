import requests
import feedparser
from typing import List, Dict

ARXIV_API = "http://export.arxiv.org/api/query"

def search_arxiv(query: str, max_results: int = 5) -> List[Dict]:
    # Use arXiv's Atom feed
    params = {
        "search_query": f"all:{query}",
        "start": 0,
        "max_results": max_results,
        "sortBy": "lastUpdatedDate",
        "sortOrder": "descending"
    }
    resp = requests.get(ARXIV_API, params=params, timeout=20)
    resp.raise_for_status()
    feed = feedparser.parse(resp.text)

    papers = []
    for entry in feed.entries:
        link = ""
        for l in getattr(entry, "links", []):
            if getattr(l, "rel", "") == "alternate":
                link = getattr(l, "href", "")
                break
        authors = [a.name for a in getattr(entry, "authors", [])]
        abstract = getattr(entry, "summary", "").replace("\n", " ").strip()
        papers.append({
            "title": getattr(entry, "title", ""),
            "authors": authors,
            "link": link or getattr(entry, "id", ""),
            "abstract": abstract
        })
    return papers
